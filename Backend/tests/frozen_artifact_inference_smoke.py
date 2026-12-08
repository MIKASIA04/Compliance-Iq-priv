"""Read-only smoke test for the approved frozen ML artifacts.

This test loads the committed model and SHAP explainer and runs one inference.
It does not train, write, replace, or otherwise modify either artifact. It does
not access IFCB-10K, ChromaDB, Neo4j, or external datasets.
"""
import hashlib
import unittest
from pathlib import Path

from ml import pipeline


class FrozenArtifactInferenceSmokeTest(unittest.TestCase):
    def test_frozen_model_and_explainer_load_and_score(self):
        model_path = Path("ml/model.pkl")
        explainer_path = Path("ml/shap_explainer.pkl")
        self.assertTrue(model_path.is_file(), "Frozen model artifact is missing")
        self.assertTrue(explainer_path.is_file(), "Frozen SHAP artifact is missing")

        before = {
            path: hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (model_path, explainer_path)
        }

        old_model, old_explainer = pipeline._model, pipeline._explainer
        try:
            pipeline._model = None
            pipeline._explainer = None
            result = pipeline.analyze_transaction({
                "sender_account": "CI-SMOKE-SENDER",
                "receiver_account": "CI-SMOKE-RECEIVER",
                "amount": 12500.0,
                "hour_of_day": 12,
                "tx_count_7d": 2,
                "kyc_verified": True,
            })
            self.assertIsInstance(result, dict)
            self.assertIn(result.get("risk_level"), {"HIGH", "MEDIUM", "LOW"})
            probability = result.get("ml_probability")
            self.assertIsInstance(probability, (int, float))
            self.assertGreaterEqual(probability, 0.0)
            self.assertLessEqual(probability, 1.0)
            self.assertIsInstance(result.get("flagged"), bool)
            self.assertIsInstance(result.get("rule_violations"), list)
            self.assertIsInstance(result.get("shap_explanation"), list)
            self.assertGreaterEqual(len(result["shap_explanation"]), 1)
            self.assertIsInstance(result.get("summary"), str)
        finally:
            pipeline._model, pipeline._explainer = old_model, old_explainer

        after = {
            path: hashlib.sha256(path.read_bytes()).hexdigest()
            for path in (model_path, explainer_path)
        }
        self.assertEqual(before, after, "Frozen artifacts changed during inference")


if __name__ == "__main__":
    unittest.main()
