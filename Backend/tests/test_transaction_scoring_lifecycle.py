"""Transaction scoring persistence and failure-path regression tests.

Uses an isolated in-memory SQLite database and a mocked inference function.
Frozen model artifacts, external datasets, Neo4j and IFCB-10K are untouched.
"""
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import main
from app.database import Alert, Base, Transaction, User


class TestTransactionScoringLifecycle(unittest.TestCase):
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
            id="analyst-transaction-test",
            email="analyst@example.com",
            hashed_password="not-used-by-this-test",
            role="analyst",
            is_active=True,
        )
        self.db.add(self.user)
        self.db.commit()
        self.request = main.TransactionCheckRequest(
            sender_account="ACC-001",
            receiver_account="ACC-002",
            amount=12500.0,
            transaction_type="transfer",
            hour_of_day=12,
            tx_count_7d=2,
            kyc_verified=True,
        )

    def tearDown(self):
        self.db.close()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def test_inference_failure_rolls_back_pending_transaction(self):
        with patch.object(main, "analyze_transaction", side_effect=RuntimeError("model unavailable")):
            with self.assertRaises(HTTPException) as caught:
                main.check_transaction(self.request, current_user=self.user, db=self.db)
        self.assertEqual(caught.exception.status_code, 503)
        self.assertEqual(self.db.query(Transaction).count(), 0)
        self.assertEqual(self.db.query(Alert).count(), 0)

    def test_valid_flagged_result_commits_transaction_and_alert(self):
        inference = {
            "risk_level": "HIGH",
            "ml_probability": 0.91,
            "flagged": True,
            "rule_violations": [{
                "rule_id": "R001",
                "rule_name": "Large Transaction Review",
                "regulation_source": "PMLA review",
                "description": "Review required",
                "severity": "HIGH",
            }],
            "shap_explanation": [{
                "feature_name": "amount",
                "contribution": 0.42,
                "direction": "increases_risk",
            }],
            "summary": "High-risk transaction requires review.",
        }
        with patch.object(main, "analyze_transaction", return_value=inference):
            response = main.check_transaction(self.request, current_user=self.user, db=self.db)

        tx = self.db.query(Transaction).one()
        alert = self.db.query(Alert).one()
        self.assertEqual(tx.status, "flagged")
        self.assertAlmostEqual(tx.risk_score, 0.91)
        self.assertEqual(alert.transaction_id, tx.id)
        self.assertEqual(alert.status, "open")
        self.assertTrue(response["flagged"])
        self.assertEqual(response["alert_id"], alert.id)

    def test_inconsistent_flagged_value_is_rejected_and_rolled_back(self):
        inference = {
            "risk_level": "LOW",
            "ml_probability": 0.1,
            "flagged": True,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No findings.",
        }
        with patch.object(main, "analyze_transaction", return_value=inference):
            with self.assertRaises(HTTPException) as caught:
                main.check_transaction(self.request, current_user=self.user, db=self.db)
        self.assertEqual(caught.exception.status_code, 503)
        self.assertEqual(self.db.query(Transaction).count(), 0)
        self.assertEqual(self.db.query(Alert).count(), 0)


if __name__ == "__main__":
    unittest.main()
