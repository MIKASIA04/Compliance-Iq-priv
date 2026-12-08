"""Offline tests for external deterministic-rule evaluation; no model or services."""
import unittest
from unittest.mock import patch

from external_validation.evaluate_rules import audited_archive_hash, calculate, prior_sender_counts


class TestAuditHashCompatibility(unittest.TestCase):
    def test_reads_hash_from_enriched_dataset_audit(self):
        self.assertEqual(
            audited_archive_hash({"dataset": {"archive_sha256": "abc"}}),
            "abc",
        )

    def test_reads_hash_from_raw_acquisition_audit(self):
        self.assertEqual(
            audited_archive_hash({"archive_sha256": "def"}),
            "def",
        )

    def test_missing_hash_returns_none(self):
        self.assertIsNone(audited_archive_hash({"files": []}))


class TestPriorSenderCounts(unittest.TestCase):
    def test_excludes_same_timestamp_and_future_rows(self):
        rows = [
            {"timestamp": "2024-01-01 00:00:00", "sender_account": "A"},
            {"timestamp": "2024-01-01 00:00:00", "sender_account": "A"},
            {"timestamp": "2024-01-02 00:00:00", "sender_account": "A"},
        ]
        _, counts = prior_sender_counts(rows)
        self.assertEqual(counts, [0, 0, 2])

    def test_seven_day_left_boundary_is_included(self):
        rows = [
            {"timestamp": "2024-01-01 00:00:00", "sender_account": "A"},
            {"timestamp": "2024-01-08 00:00:00", "sender_account": "A"},
        ]
        _, counts = prior_sender_counts(rows)
        self.assertEqual(counts, [0, 1])


class TestChronologicalRuleEvaluation(unittest.TestCase):
    def make_row(self, stamp, label, scenario="NORMAL", amount="100"):
        return {
            "transaction_id": stamp,
            "timestamp": stamp,
            "sender_account": "A",
            "amount": amount,
            "fraud_label": str(label),
            "fraud_scenario": scenario,
        }

    @patch("external_validation.evaluate_rules.check_rules", return_value=[])
    def test_only_final_twenty_percent_is_scored(self, mocked):
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 11)
        ]
        result = calculate(rows)
        self.assertEqual(result["training_period_transactions"], 8)
        self.assertEqual(result["test_transactions"], 2)
        self.assertEqual(mocked.call_count, 2)
        self.assertEqual(result["test_positive_labels"], 0)

    @patch("external_validation.evaluate_rules.check_rules")
    def test_scenario_recall_counts_true_positives_not_all_alerts(self, mocked):
        from types import SimpleNamespace
        # The negative scenario row triggers a rule; it must count as an FP,
        # not as a detected fraud when calculating scenario recall.
        mocked.side_effect = lambda tx: (
            [SimpleNamespace(rule_id="R001")] if tx["amount"] > 1000 else []
        )
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 9)
        ] + [
            self.make_row("2024-01-09 00:00:00", 1, "ACCOUNT_TAKEOVER", amount="100"),
            self.make_row("2024-01-10 00:00:00", 0, "ACCOUNT_TAKEOVER", amount="2000"),
        ]
        result = calculate(rows)
        scenario = result["per_scenario"]["ACCOUNT_TAKEOVER"]
        self.assertEqual(scenario["positive_labels"], 1)
        self.assertEqual(scenario["true_positives"], 0)
        self.assertEqual(scenario["false_positives"], 1)
        self.assertEqual(scenario["recall"], 0.0)

    def test_rejects_non_finite_amount(self):
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 9)
        ] + [
            self.make_row("2024-01-09 00:00:00", 1, "ACCOUNT_TAKEOVER", amount="nan"),
            self.make_row("2024-01-10 00:00:00", 0),
        ]
        with self.assertRaisesRegex(ValueError, "finite and positive"):
            calculate(rows)

    def test_rejects_duplicate_transaction_ids(self):
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 9)
        ] + [
            self.make_row("2024-01-09 00:00:00", 1, "ACCOUNT_TAKEOVER"),
            self.make_row("2024-01-10 00:00:00", 0),
        ]
        rows[-1]["transaction_id"] = rows[-2]["transaction_id"]
        with self.assertRaisesRegex(ValueError, "Duplicate transaction_id"):
            calculate(rows)

    def test_rejects_missing_sender_account(self):
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 9)
        ] + [
            self.make_row("2024-01-09 00:00:00", 1, "ACCOUNT_TAKEOVER"),
            self.make_row("2024-01-10 00:00:00", 0),
        ]
        rows[0]["sender_account"] = " "
        with self.assertRaisesRegex(ValueError, "sender_account"):
            calculate(rows)

    def test_rejects_non_binary_label(self):
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 9)
        ] + [
            self.make_row("2024-01-09 00:00:00", 2),
            self.make_row("2024-01-10 00:00:00", 0),
        ]
        with self.assertRaises(ValueError):
            calculate(rows)


class TestExternalKycRuleExclusion(unittest.TestCase):
    def test_external_evaluation_never_fires_undefined_kyc_rule(self):
        """The evaluator must disable R004 rather than invent a KYC mapping."""
        from unittest.mock import patch
        from ml.rule_engine import check_rules as real_check_rules

        rows = [
            {
                "transaction_id": f"tx-{day}",
                "timestamp": f"2024-01-{day:02d} 00:00:00",
                "sender_account": "A",
                "amount": "100",
                "fraud_label": "0",
                "fraud_scenario": "NORMAL",
            }
            for day in range(1, 11)
        ]
        with patch(
            "external_validation.evaluate_rules.check_rules",
            wraps=real_check_rules,
        ) as checked:
            result = calculate(rows)

        self.assertEqual(result["rules_included"], ["R001", "R002", "R003", "R005", "R006"])
        self.assertEqual(result["excluded_rule"].split()[0], "R004")
        self.assertEqual(checked.call_count, 2)
        for call in checked.call_args_list:
            self.assertIs(call.args[0]["kyc_verified"], True)
            self.assertNotIn("R004", [finding.rule_id for finding in real_check_rules(call.args[0])])


class TestPriorNetworkFeatures(unittest.TestCase):
    def test_features_use_only_strictly_prior_events_and_exclude_ties(self):
        import pandas as pd
        from external_validation.run_reproducible_benchmark import prior_network_features

        frame = pd.DataFrame([
            {"timestamp": pd.Timestamp("2024-01-01 00:00:00"), "amount": 10.0,
             "sender_account": "A", "receiver_account": "B", "device_id": "D1", "ip_id": "I1"},
            {"timestamp": pd.Timestamp("2024-01-01 00:00:00"), "amount": 20.0,
             "sender_account": "A", "receiver_account": "C", "device_id": "D2", "ip_id": "I2"},
            {"timestamp": pd.Timestamp("2024-01-02 00:00:00"), "amount": 30.0,
             "sender_account": "A", "receiver_account": "B", "device_id": "D1", "ip_id": "I1"},
        ])
        features = prior_network_features(frame)
        self.assertEqual(features.loc[0, "sender_count_7d"], 0)
        self.assertEqual(features.loc[1, "sender_count_7d"], 0)
        self.assertEqual(features.loc[2, "sender_count_7d"], 2)
        self.assertEqual(features.loc[2, "sender_amount_sum_7d"], 30.0)
        self.assertEqual(features.loc[2, "sender_unique_receivers_7d"], 2)
        self.assertEqual(features.loc[2, "receiver_count_7d"], 1)

    def test_missing_receiver_device_and_ip_are_supported(self):
        import pandas as pd
        from external_validation.run_reproducible_benchmark import prior_network_features

        frame = pd.DataFrame([
            {"timestamp": pd.Timestamp("2024-01-01 00:00:00"), "amount": 10.0,
             "sender_account": "A", "receiver_account": None, "device_id": None, "ip_id": None},
            {"timestamp": pd.Timestamp("2024-01-02 00:00:00"), "amount": 20.0,
             "sender_account": "A", "receiver_account": None, "device_id": None, "ip_id": None},
        ])
        features = prior_network_features(frame)
        self.assertEqual(features.loc[1, "sender_count_7d"], 1)
        self.assertEqual(features.loc[1, "sender_unique_receivers_7d"], 0)
        self.assertEqual(features.loc[1, "device_count_30d"], 0)
        self.assertEqual(features.loc[1, "ip_count_30d"], 0)


if __name__ == "__main__":
    unittest.main()
