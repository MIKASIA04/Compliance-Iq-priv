"""Tests for ML-service request validation and fail-closed inference behavior."""
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from pydantic import ValidationError

from ml_service.main import app
from ml_service.schemas import PredictionRequest


class MLServiceTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.payload = {
            "sender_account": "ACC001",
            "receiver_account": "ACC002",
            "amount": 250.0,
            "transaction_type": "transfer",
            "hour_of_day": 12,
            "tx_count_7d": 1,
            "kyc_verified": True,
        }

    def test_rejects_invalid_prediction_inputs(self):
        for field, value in (
            ("amount", 0), ("amount", float("inf")),
            ("hour_of_day", 24), ("tx_count_7d", -1),
            ("transaction_type", "unknown"), ("sender_account", "   "),
        ):
            data = dict(self.payload)
            data[field] = value
            with self.subTest(field=field), self.assertRaises(ValidationError):
                PredictionRequest.model_validate(data)

    @patch("ml_service.predict.model.predict", side_effect=RuntimeError("artifact missing"))
    def test_predict_returns_503_when_pipeline_unavailable(self, mocked_predict):
        response = self.client.post("/predict", json=self.payload)
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("artifact missing", response.text)
        mocked_predict.assert_called_once()

    @patch("ml_service.main.model.predict", side_effect=FileNotFoundError("model.pkl"))
    def test_health_returns_503_when_model_missing(self, mocked_predict):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 503)
        mocked_predict.assert_called_once()

    @patch(
        "ml_service.main.model.predict",
        return_value={
            "risk_level": "LOW", "ml_probability": 0.1,
            "rule_violations": [], "shap_explanation": [],
            "summary": "No risk detected.", "flagged": False,
        },
    )
    def test_health_requires_successful_inference(self, mocked_predict):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["inference"], "available")
        mocked_predict.assert_called_once()


    def test_prediction_response_rejects_unknown_risk_level_and_invalid_probability(self):
        valid = {
            "risk_level": "LOW",
            "ml_probability": 0.1,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No risk detected.",
            "flagged": False,
        }
        from ml_service.schemas import PredictionResponse

        for field, value in (
            ("risk_level", "CRITICAL"),
            ("risk_level", "low"),
            ("ml_probability", float("nan")),
            ("ml_probability", 1.01),
            ("summary", ""),
        ):
            data = dict(valid)
            data[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValidationError):
                PredictionResponse.model_validate(data)

    @patch(
        "ml_service.predict.model.predict",
        return_value={
            "risk_level": "UNRECOGNIZED",
            "ml_probability": 0.1,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No risk detected.",
            "flagged": False,
        },
    )
    def test_predict_returns_503_when_pipeline_risk_level_is_invalid(self, mocked_predict):
        response = self.client.post("/predict", json=self.payload)
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("UNRECOGNIZED", response.text)
        mocked_predict.assert_called_once()


    def test_prediction_response_rejects_inconsistent_risk_and_flagged_fields(self):
        from ml_service.schemas import PredictionResponse

        valid = {
            "risk_level": "LOW",
            "ml_probability": 0.1,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "No risk detected.",
            "flagged": False,
        }
        invalid_cases = (
            {"risk_level": "HIGH", "flagged": False},
            {"risk_level": "MEDIUM", "flagged": False},
            {"risk_level": "LOW", "flagged": False,
             "rule_violations": [{"rule_id": "R-1"}]},
        )
        for overrides in invalid_cases:
            with self.subTest(overrides=overrides), self.assertRaises(ValidationError):
                PredictionResponse.model_validate({**valid, **overrides})

        self.assertEqual(
            PredictionResponse.model_validate({
                **valid,
                "risk_level": "HIGH",
                "flagged": True,
            }).risk_level,
            "HIGH",
        )

    @patch(
        "ml_service.predict.model.predict",
        return_value={
            "risk_level": "HIGH",
            "ml_probability": 0.9,
            "rule_violations": [],
            "shap_explanation": [],
            "summary": "Risk found.",
            "flagged": False,
        },
    )
    def test_predict_fails_closed_for_inconsistent_high_risk_response(self, mocked_predict):
        response = self.client.post("/predict", json=self.payload)
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("Risk found", response.text)
        mocked_predict.assert_called_once()


if __name__ == "__main__":
    unittest.main()
