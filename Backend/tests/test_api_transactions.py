"""Isolated API integration tests for transaction persistence and ML failures.

These tests use an in-memory SQLite database and mocked inference. They do not
start the application lifespan, connect to Neo4j, or load/modify ML artifacts.
Run from Backend/ with:
    python -m unittest discover -s tests -v
"""
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Alert, Base, Transaction, User, get_db
from app.main import app, get_current_user


class TestTransactionAPI(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.TestSession = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=self.engine,
        )
        Base.metadata.create_all(bind=self.engine)

        def override_get_db():
            db = self.TestSession()
            try:
                yield db
            finally:
                db.close()

        test_user = User(
            id="integration-test-user",
            email="analyst@example.test",
            hashed_password="not-used",
            role="analyst",
            is_active=True,
        )
        app.dependency_overrides[get_db] = override_get_db
        app.dependency_overrides[get_current_user] = lambda: test_user
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def payload(self, amount=12500):
        return {
            "sender_account": "ACC001",
            "receiver_account": "ACC002",
            "amount": amount,
            "transaction_type": "transfer",
            "hour_of_day": 12,
            "tx_count_7d": 2,
            "kyc_verified": True,
        }

    def counts(self):
        with self.TestSession() as db:
            return (
                db.query(Transaction).count(),
                db.query(Alert).count(),
            )

    @patch("app.main.analyze_transaction", side_effect=RuntimeError("model unavailable"))
    def test_inference_failure_rolls_back_pending_transaction(self, mocked_inference):
        response = self.client.post("/transactions/check", json=self.payload())
        self.assertEqual(response.status_code, 503)
        self.assertEqual(self.counts(), (0, 0))
        mocked_inference.assert_called_once()

    @patch(
        "app.main.analyze_transaction",
        return_value={
            "risk_level": "LOW",
            "ml_probability": 0.12,
            "flagged": False,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No risk detected.",
        },
    )
    def test_clean_transaction_is_persisted_without_alert(self, mocked_inference):
        response = self.client.post("/transactions/check", json=self.payload())
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["flagged"])
        self.assertEqual(self.counts(), (1, 0))
        with self.TestSession() as db:
            transaction = db.query(Transaction).one()
            self.assertEqual(transaction.status, "clean")
            self.assertAlmostEqual(transaction.risk_score, 0.12)

    @patch(
        "app.main.analyze_transaction",
        return_value={
            "risk_level": "HIGH",
            "ml_probability": 0.91,
            "flagged": True,
            "rule_violations": [
                {
                    "rule_id": "R001",
                    "rule_name": "Large Transaction — Enhanced Review",
                    "regulation_source": "AML review",
                    "description": "High-value transaction review.",
                    "severity": "HIGH",
                }
            ],
            "shap_explanation": [{"feature_name": "amount", "contribution": 0.7}],
            "summary": "High risk transaction.",
        },
    )
    def test_flagged_transaction_and_alert_are_committed_together(self, mocked_inference):
        response = self.client.post(
            "/transactions/check",
            json=self.payload(amount=1200000),
        )
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertTrue(body["flagged"])
        self.assertIsNotNone(body["alert_id"])
        self.assertEqual(self.counts(), (1, 1))
        with self.TestSession() as db:
            transaction = db.query(Transaction).one()
            alert = db.query(Alert).one()
            self.assertEqual(transaction.status, "flagged")
            self.assertEqual(alert.transaction_id, transaction.id)
            self.assertEqual(alert.status, "open")
            self.assertEqual(alert.risk_level, "high")

    @patch("app.main.analyze_transaction", side_effect=RuntimeError("artifact missing"))
    def test_ml_health_reports_unavailable_pipeline(self, mocked_inference):
        response = self.client.get("/ml/health")
        self.assertEqual(response.status_code, 503)
        mocked_inference.assert_called_once()


if __name__ == "__main__":
    unittest.main()
