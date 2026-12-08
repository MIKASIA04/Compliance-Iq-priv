"""Isolated API safety tests.

These tests call route functions with a disposable in-memory SQLite database.
They do not start the application lifespan, contact Neo4j, or load ML artifacts.
The inference function is mocked so the approved frozen artifacts are untouched.
"""
import os
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import main
from app.database import Alert, Base, Transaction, User


class TestApiSafety(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.Session = sessionmaker(bind=self.engine, autoflush=False, autocommit=False)
        Base.metadata.create_all(bind=self.engine)
        self.db = self.Session()
        self.user = User(
            id="test-user-1",
            email="analyst@example.com",
            hashed_password="not-used-in-these-tests",
            role="analyst",
        )
        self.db.add(self.user)
        self.db.commit()

    def tearDown(self):
        self.db.close()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    @staticmethod
    def request():
        return main.TransactionCheckRequest(
            sender_account="ACC001",
            receiver_account="ACC002",
            amount=12500.0,
            transaction_type="transfer",
            hour_of_day=12,
            tx_count_7d=2,
            kyc_verified=True,
        )

    def clean_result(self):
        return {
            "risk_level": "LOW",
            "ml_probability": 0.12,
            "flagged": False,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No alert generated.",
        }

    def flagged_result(self):
        return {
            "risk_level": "HIGH",
            "ml_probability": 0.91,
            "flagged": True,
            "rule_violations": [{
                "rule_name": "Large Transaction — Enhanced Review",
                "regulation_source": "PMLA 2002",
            }],
            "shap_explanation": [{"feature_name": "amount", "contribution": 0.8}],
            "summary": "High risk transaction.",
        }

    def test_demo_user_provisioning_is_rejected_in_production(self):
        with patch.dict(os.environ, {
            "ENVIRONMENT": "production",
            "CREATE_DEMO_USERS": "true",
        }, clear=False):
            with self.assertRaisesRegex(RuntimeError, "must be disabled in production"):
                main.validate_demo_user_configuration()

    def test_demo_user_passwords_must_be_unique(self):
        with patch.dict(os.environ, {
            "ENVIRONMENT": "development",
            "CREATE_DEMO_USERS": "true",
            "DEMO_ADMIN_PASSWORD": "same-password-123",
            "DEMO_OFFICER_PASSWORD": "same-password-123",
            "DEMO_ANALYST_PASSWORD": "different-password-456",
        }, clear=False):
            with self.assertRaisesRegex(RuntimeError, "different password"):
                main.validate_demo_user_configuration()

    def test_demo_user_passwords_must_fit_bcrypt_byte_limit(self):
        with patch.dict(os.environ, {
            "ENVIRONMENT": "development",
            "CREATE_DEMO_USERS": "true",
            "DEMO_ADMIN_PASSWORD": "a" * 73,
            "DEMO_OFFICER_PASSWORD": "officer-password-123",
            "DEMO_ANALYST_PASSWORD": "analyst-password-123",
        }, clear=False):
            with self.assertRaisesRegex(RuntimeError, "72-byte"):
                main.validate_demo_user_configuration()

    def test_demo_user_provisioning_remains_opt_in_outside_production(self):
        with patch.dict(os.environ, {
            "ENVIRONMENT": "development",
            "CREATE_DEMO_USERS": "true",
            "DEMO_ADMIN_PASSWORD": "admin-password-123",
            "DEMO_OFFICER_PASSWORD": "officer-password-123",
            "DEMO_ANALYST_PASSWORD": "analyst-password-123",
        }, clear=False):
            main.validate_demo_user_configuration()

    def test_clean_transaction_is_saved_without_alert(self):
        with patch.object(main, "analyze_transaction", return_value=self.clean_result()):
            response = main.check_transaction(self.request(), self.user, self.db)

        self.assertFalse(response["flagged"])
        self.assertEqual(self.db.query(Transaction).count(), 1)
        self.assertEqual(self.db.query(Alert).count(), 0)
        tx = self.db.query(Transaction).one()
        self.assertEqual(tx.status, "clean")
        self.assertAlmostEqual(tx.risk_score, 0.12)
        self.assertIsNotNone(tx.checked_at)

    def test_flagged_transaction_and_alert_are_saved_together(self):
        with patch.object(main, "analyze_transaction", return_value=self.flagged_result()):
            response = main.check_transaction(self.request(), self.user, self.db)

        self.assertTrue(response["flagged"])
        self.assertIsNotNone(response["alert_id"])
        tx = self.db.query(Transaction).one()
        alert = self.db.query(Alert).one()
        self.assertEqual(tx.status, "flagged")
        self.assertEqual(alert.transaction_id, tx.id)
        self.assertEqual(alert.status, "open")
        self.assertEqual(alert.risk_level, "high")

    def test_commit_failure_rolls_back_transaction_and_alert(self):
        with patch.object(main, "analyze_transaction", return_value=self.flagged_result()):
            with patch.object(self.db, "commit", side_effect=RuntimeError("database write failed")):
                with self.assertRaises(HTTPException) as caught:
                    main.check_transaction(self.request(), self.user, self.db)

        self.assertEqual(caught.exception.status_code, 503)
        self.assertEqual(self.db.query(Transaction).count(), 0)
        self.assertEqual(self.db.query(Alert).count(), 0)

    def test_inference_exception_rolls_back_pending_transaction(self):
        with patch.object(main, "analyze_transaction", side_effect=RuntimeError("model unavailable")):
            with self.assertRaises(HTTPException) as caught:
                main.check_transaction(self.request(), self.user, self.db)

        self.assertEqual(caught.exception.status_code, 503)
        self.assertEqual(self.db.query(Transaction).count(), 0)
        self.assertEqual(self.db.query(Alert).count(), 0)

    def test_malformed_inference_result_fails_closed(self):
        with patch.object(main, "analyze_transaction", return_value={"risk_level": "LOW"}):
            with self.assertRaises(HTTPException) as caught:
                main.check_transaction(self.request(), self.user, self.db)

        self.assertEqual(caught.exception.status_code, 503)
        self.assertEqual(self.db.query(Transaction).count(), 0)

    def test_ml_health_rejects_malformed_inference_result(self):
        with patch.object(main, "analyze_transaction", return_value={"risk_level": "LOW"}):
            with self.assertRaises(HTTPException) as caught:
                main.ml_health()
        self.assertEqual(caught.exception.status_code, 503)

    def test_ml_health_accepts_valid_inference_result(self):
        with patch.object(main, "analyze_transaction", return_value=self.clean_result()):
            response = main.ml_health()
        self.assertEqual(response["status"], "healthy")

    def test_transaction_rejects_inconsistent_flagged_result(self):
        result = self.clean_result()
        result["flagged"] = True
        with patch.object(main, "analyze_transaction", return_value=result):
            with self.assertRaises(HTTPException) as caught:
                main.check_transaction(self.request(), self.user, self.db)
        self.assertEqual(caught.exception.status_code, 503)
        self.assertEqual(self.db.query(Transaction).count(), 0)

    def test_ml_health_rejects_inconsistent_flagged_result(self):
        result = self.clean_result()
        result["flagged"] = True
        with patch.object(main, "analyze_transaction", return_value=result):
            with self.assertRaises(HTTPException) as caught:
                main.ml_health()
        self.assertEqual(caught.exception.status_code, 503)

    def test_ml_health_returns_503_when_inference_fails(self):
        with patch.object(main, "analyze_transaction", side_effect=RuntimeError("artifact unavailable")):
            with self.assertRaises(HTTPException) as caught:
                main.ml_health()

        self.assertEqual(caught.exception.status_code, 503)

    def test_role_guard_rejects_analyst_from_officer_action(self):
        officer_or_admin = main.require_roles(["officer", "admin"])
        with self.assertRaises(HTTPException) as caught:
            officer_or_admin(self.user)

        self.assertEqual(caught.exception.status_code, 403)


    def test_dashboard_reports_degraded_when_ml_inference_is_unavailable(self):
        with patch.object(main, "analyze_transaction", side_effect=RuntimeError("artifact unavailable")):
            response = main.dashboard_summary(self.user, self.db)
        self.assertEqual(response["system_status"], "degraded")
        self.assertIn("alerts_today", response)
        self.assertIn("total_open", response)

    def test_dashboard_reports_operational_when_ml_inference_is_healthy(self):
        with patch.object(main, "analyze_transaction", return_value=self.clean_result()):
            response = main.dashboard_summary(self.user, self.db)
        self.assertEqual(response["system_status"], "operational")


if __name__ == "__main__":
    unittest.main()
