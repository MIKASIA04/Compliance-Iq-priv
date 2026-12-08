"""Offline regression tests for the external-only ML benchmark."""
import unittest
import pandas as pd
import numpy as np

from external_validation.run_reproducible_benchmark import (
    FEATURES_18, prior_network_features, train_and_score,
)


class TestPriorOnlyFeatureGeneration(unittest.TestCase):
    def frame(self):
        return pd.DataFrame([
            {"timestamp": pd.Timestamp("2024-01-01 00:00:00"), "amount": 100.0,
             "sender_account": "A", "receiver_account": "B", "device_id": "D1", "ip_id": "IP1"},
            {"timestamp": pd.Timestamp("2024-01-01 00:00:00"), "amount": 200.0,
             "sender_account": "A", "receiver_account": "C", "device_id": "D2", "ip_id": "IP2"},
            {"timestamp": pd.Timestamp("2024-01-02 00:00:00"), "amount": 300.0,
             "sender_account": "A", "receiver_account": "B", "device_id": "D1", "ip_id": "IP1"},
            {"timestamp": pd.Timestamp("2024-02-05 00:00:00"), "amount": 400.0,
             "sender_account": "A", "receiver_account": "B", "device_id": "D1", "ip_id": "IP1"},
        ])

    def test_same_timestamp_rows_do_not_leak_into_each_other(self):
        features = prior_network_features(self.frame())
        self.assertEqual(features.loc[0, "sender_count_7d"], 0)
        self.assertEqual(features.loc[1, "sender_count_7d"], 0)

    def test_prior_events_are_counted_for_next_timestamp(self):
        features = prior_network_features(self.frame())
        self.assertEqual(features.loc[2, "sender_count_7d"], 2)
        self.assertEqual(features.loc[2, "sender_amount_sum_7d"], 300.0)
        self.assertEqual(features.loc[2, "sender_unique_receivers_7d"], 2)

    def test_old_events_fall_outside_seven_and_thirty_day_windows(self):
        features = prior_network_features(self.frame())
        self.assertEqual(features.loc[3, "sender_count_7d"], 0)
        self.assertEqual(features.loc[3, "sender_count_30d"], 0)

    def test_device_account_count_includes_sender_and_receiver(self):
        features = prior_network_features(self.frame())
        self.assertEqual(features.loc[2, "device_unique_senders_30d"], 1)
        self.assertEqual(features.loc[2, "device_unique_accounts_30d"], 2)

    def test_ip_account_count_includes_sender_and_receiver(self):
        features = prior_network_features(self.frame())
        self.assertEqual(features.loc[2, "ip_unique_senders_30d"], 1)
        self.assertEqual(features.loc[2, "ip_unique_accounts_30d"], 2)

    def test_feature_schema_is_exactly_eighteen_columns(self):
        features = prior_network_features(self.frame())
        self.assertEqual(list(features.columns), FEATURES_18)
        self.assertEqual(features.shape, (4, 18))


class TestModelRunner(unittest.TestCase):
    def test_training_returns_scores_and_binary_predictions(self):
        X_train = pd.DataFrame({"x": [0, 1, 2, 3, 4, 5, 6, 7]})
        y_train = np.array([0, 0, 0, 0, 1, 1, 1, 1])
        X_test = pd.DataFrame({"x": [0.5, 6.5]})
        y_test = np.array([0, 1])
        metrics, predictions, probabilities = train_and_score(
            X_train, y_train, X_test, y_test, "smoke"
        )
        self.assertEqual(metrics["confusion_matrix"]["tn"] + metrics["confusion_matrix"]["fp"]
                         + metrics["confusion_matrix"]["fn"] + metrics["confusion_matrix"]["tp"], 2)
        self.assertEqual(set(predictions.tolist()).issubset({0, 1}), True)
        self.assertTrue(np.isfinite(probabilities).all())
        self.assertEqual(len(predictions), 2)


if __name__ == "__main__":
    unittest.main()
