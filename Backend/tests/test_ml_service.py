"""Tests for the optional ML microservice adapter and health endpoint.

Inference is mocked; tests do not deserialize or modify frozen model artifacts.
"""
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from ml_service.main import app


class TestMLServiceHTTP(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def tearDown(self):
        self.client.close()

    @staticmethod
    def inference_result():
        return {
            "risk_level": "LOW",
            "ml_probability": 0.12,
            "flagged": False,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No risk indicators.",
        }

    def test_predict_rejects_invalid_transaction_payload(self):
        response = self.client.post(
            "/predict",
            json={
                "sender_account": "   ",
                "receiver_account": "ACC002",
                "amount": 0,
                "transaction_type": "unknown",
                "hour_of_day": 24,
                "tx_count_7d": -1,
                "kyc_verified": True,
            },
        )
        self.assertEqual(response.status_code, 422)

    def test_predict_rejects_unexpected_request_fields(self):
        response = self.client.post(
            "/predict",
            json={
                "sender_account": "ACC001",
                "receiver_account": "ACC002",
                "amount": 1000,
                "transaction_type": "transfer",
                "hour_of_day": 12,
                "tx_count_7d": 1,
                "kyc_verified": True,
                "risk_override": "LOW",
            },
        )
        self.assertEqual(response.status_code, 422)

    @patch("ml_service.model_loader.analyze_transaction", return_value={
        "risk_level": "INVALID",
        "ml_probability": 0.12,
        "flagged": False,
        "rule_violations": [],
        "shap_explanation": [],
        "summary": "Invalid risk label.",
    })
    def test_predict_rejects_invalid_risk_level(self, mocked):
        response = self.client.post(
            "/predict",
            json={
                "sender_account": "ACC001",
                "receiver_account": "ACC002",
                "amount": 1000,
                "transaction_type": "transfer",
                "hour_of_day": 12,
                "tx_count_7d": 1,
                "kyc_verified": True,
            },
        )
        self.assertEqual(response.status_code, 503)

    @patch("ml_service.model_loader.analyze_transaction", return_value={
        "risk_level": "LOW",
        "ml_probability": 1.5,
        "flagged": False,
        "rule_violations": [],
        "shap_explanation": [],
        "summary": "Invalid probability.",
    })
    def test_predict_rejects_probability_out_of_range(self, mocked):
        response = self.client.post(
            "/predict",
            json={
                "sender_account": "ACC001",
                "receiver_account": "ACC002",
                "amount": 1000,
                "transaction_type": "transfer",
                "hour_of_day": 12,
                "tx_count_7d": 1,
                "kyc_verified": True,
            },
        )
        self.assertEqual(response.status_code, 503)

    @patch("ml_service.model_loader.analyze_transaction")
    def test_predict_returns_pipeline_result(self, mocked):
        mocked.return_value = self.inference_result()
        response = self.client.post(
            "/predict",
            json={
                "sender_account": "ACC001",
                "receiver_account": "ACC002",
                "amount": 1000,
                "transaction_type": "transfer",
                "hour_of_day": 12,
                "tx_count_7d": 1,
                "kyc_verified": True,
            },
        )
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["risk_level"], "LOW")
        self.assertFalse(response.json()["flagged"])
        mocked.assert_called_once()

    @patch("ml_service.model_loader.analyze_transaction")
    def test_health_uses_shared_pipeline_and_returns_healthy(self, mocked):
        mocked.return_value = self.inference_result()
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["status"], "healthy")
        mocked.assert_called_once()

    @patch("ml_service.model_loader.analyze_transaction", return_value={
        "risk_level": "LOW",
        "ml_probability": 0.12,
        "flagged": True,
        "rule_violations": [],
        "shap_explanation": [],
        "summary": "Inconsistent flag.",
    })
    def test_health_rejects_inconsistent_flag(self, mocked):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 503)
        mocked.assert_called_once()

    @patch("ml_service.model_loader.analyze_transaction", return_value={
        "risk_level": "LOW",
        "ml_probability": 0.12,
        "flagged": False,
        "rule_violations": [],
        "shap_explanation": "not-a-list",
        "summary": "Invalid SHAP output.",
    })
    def test_health_rejects_malformed_shap_output(self, mocked):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 503)
        mocked.assert_called_once()

    @patch("ml_service.model_loader.analyze_transaction", side_effect=FileNotFoundError("frozen artifact missing"))
    def test_health_reports_unavailable_when_pipeline_cannot_load(self, mocked):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 503)
        mocked.assert_called_once()

    @patch("ml_service.model_loader.analyze_transaction", return_value={"risk_level": "LOW"})
    def test_predict_rejects_incomplete_pipeline_response(self, mocked):
        response = self.client.post(
            "/predict",
            json={
                "sender_account": "ACC001",
                "receiver_account": "ACC002",
                "amount": 1000,
                "transaction_type": "transfer",
                "hour_of_day": 12,
                "tx_count_7d": 1,
                "kyc_verified": True,
            },
        )
        self.assertEqual(response.status_code, 503)


if __name__ == "__main__":
    unittest.main()
