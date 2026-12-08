"""Offline tests for external deterministic-rule evaluation; no model or services."""
import unittest
from unittest.mock import patch

from external_validation.evaluate_rules import calculate, prior_sender_counts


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

    @patch("external_validation.evaluate_rules.check_rules", return_value=[])
    def test_scenario_recall_uses_positive_label_denominator(self, mocked):
        rows = [
            self.make_row(f"2024-01-{day:02d} 00:00:00", 0)
            for day in range(1, 9)
        ] + [
            self.make_row("2024-01-09 00:00:00", 1, "ACCOUNT_TAKEOVER"),
            self.make_row("2024-01-10 00:00:00", 0, "ACCOUNT_TAKEOVER"),
        ]
        result = calculate(rows)
        self.assertEqual(result["per_scenario"]["ACCOUNT_TAKEOVER"]["positive_labels"], 1)
        self.assertEqual(result["per_scenario"]["ACCOUNT_TAKEOVER"]["recall"], 0.0)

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


if __name__ == "__main__":
    unittest.main()
