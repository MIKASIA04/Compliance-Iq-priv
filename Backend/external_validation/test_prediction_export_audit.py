"""Unit tests for the verified external prediction export audit."""
import unittest

import pandas as pd

from external_validation.verify_prediction_export import evaluate


class TestPredictionExportMetrics(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame({
            "fraud_label": [0, 1, 1, 0],
            "fraud_scenario": ["NORMAL", "ACCOUNT_TAKEOVER", "ACCOUNT_TAKEOVER", "NORMAL"],
            "probability": [0.1, 0.9, 0.2, 0.4],
            "prediction": [0, 1, 0, 0],
        })

    def test_confusion_and_ranking_metrics(self):
        result = evaluate(self.frame, "probability", "prediction")
        self.assertEqual(
            result["confusion_matrix"],
            {"tn": 2, "fp": 0, "fn": 1, "tp": 1},
        )
        self.assertEqual(result["precision"], 1.0)
        self.assertEqual(result["recall"], 0.5)
        self.assertEqual(result["scenario_recall"]["ACCOUNT_TAKEOVER"]["positive_labels"], 2)
        self.assertEqual(result["scenario_recall"]["ACCOUNT_TAKEOVER"]["true_positives"], 1)
        self.assertEqual(result["scenario_recall"]["ACCOUNT_TAKEOVER"]["recall"], 0.5)

    def test_rejects_prediction_that_disagrees_with_threshold(self):
        self.frame.loc[2, "prediction"] = 1
        with self.assertRaisesRegex(ValueError, "does not match probability threshold"):
            evaluate(self.frame, "probability", "prediction")

    def test_rejects_probability_outside_unit_interval(self):
        self.frame.loc[0, "probability"] = 1.2
        with self.assertRaisesRegex(ValueError, "within"):
            evaluate(self.frame, "probability", "prediction")


if __name__ == "__main__":
    unittest.main()
