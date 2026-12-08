#!/usr/bin/env python3
"""Evaluate the existing deterministic rules on a chronological external test set.

Run from Backend/: python -m external_validation.evaluate_rules --archive PATH
No model/SHAP artifacts are loaded. IFCB-10K, Neo4j and ChromaDB are not accessed.
"""
from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import math
import zipfile
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

from ml.rule_engine import check_rules

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
TX_FILE = "transactions.csv"
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"
TRAIN_FRACTION = 0.80


def wilson_interval(successes: int, total: int, z: float = 1.959963984540054):
    if total == 0:
        return [None, None]
    p = successes / total
    den = 1 + z * z / total
    center = (p + z * z / (2 * total)) / den
    half = z * ((p * (1 - p) / total + z * z / (4 * total * total)) ** 0.5) / den
    return [round(center - half, 6), round(center + half, 6)]


def prior_sender_counts(rows):
    """Count same-sender transactions in [t-7 days, t), excluding ties/future rows."""
    parsed = [datetime.strptime(row["timestamp"], TIME_FORMAT) for row in rows]
    history = defaultdict(list)
    for row, stamp in zip(rows, parsed):
        sender = row["sender_account"]
        if not sender:
            raise ValueError("sender_account must be present to derive tx_count_7d")
        history[sender].append(stamp)
    for stamps in history.values():
        stamps.sort()

    window = timedelta(days=7)
    counts = []
    for row, stamp in zip(rows, parsed):
        stamps = history[row["sender_account"]]
        left = bisect.bisect_left(stamps, stamp - window)
        right = bisect.bisect_left(stamps, stamp)
        counts.append(right - left)
    return parsed, counts


def _binary_metrics(y_true, y_pred):
    tp = sum(t == 1 and p == 1 for t, p in zip(y_true, y_pred))
    fp = sum(t == 0 and p == 1 for t, p in zip(y_true, y_pred))
    fn = sum(t == 1 and p == 0 for t, p in zip(y_true, y_pred))
    tn = sum(t == 0 and p == 0 for t, p in zip(y_true, y_pred))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    fpr = fp / (fp + tn) if fp + tn else 0.0
    specificity = tn / (tn + fp) if tn + fp else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "confusion_matrix": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        "metrics": {
            "precision": {"value": round(precision, 6), "ci95_wilson": wilson_interval(tp, tp + fp), "numerator": tp, "denominator": tp + fp},
            "recall": {"value": round(recall, 6), "ci95_wilson": wilson_interval(tp, tp + fn), "numerator": tp, "denominator": tp + fn},
            "f1": round(f1, 6),
            "false_positive_rate": {"value": round(fpr, 6), "ci95_wilson": wilson_interval(fp, fp + tn), "numerator": fp, "denominator": fp + tn},
            "specificity": round(specificity, 6),
        },
    }


def calculate(rows):
    if not rows:
        raise ValueError("No transaction rows found")
    required = {"timestamp", "sender_account", "amount", "fraud_label", "fraud_scenario"}
    missing = required.difference(rows[0])
    if missing:
        raise ValueError(f"Missing required transaction columns: {sorted(missing)}")

    # Validate source fields before sorting or applying any rules. This
    # prevents NaN/Infinity and malformed labels from silently changing scores.
    seen_ids = set()
    for index, row in enumerate(rows):
        try:
            stamp = datetime.strptime(row["timestamp"], TIME_FORMAT)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid timestamp at row {index + 1}: {row.get('timestamp')!r}") from exc
        sender = str(row.get("sender_account", "")).strip()
        if not sender:
            raise ValueError(f"Missing sender_account at row {index + 1}")
        try:
            amount = float(row["amount"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid amount at row {index + 1}") from exc
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError(f"Amount must be finite and positive at row {index + 1}")
        try:
            label = int(row["fraud_label"])
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid fraud_label at row {index + 1}") from exc
        if str(row["fraud_label"]).strip() not in {"0", "1"} or label not in (0, 1):
            raise ValueError(f"fraud_label must be binary at row {index + 1}")
        transaction_id = str(row.get("transaction_id", "")).strip()
        if transaction_id:
            if transaction_id in seen_ids:
                raise ValueError(f"Duplicate transaction_id: {transaction_id}")
            seen_ids.add(transaction_id)
        if not str(row.get("fraud_scenario", "")).strip():
            raise ValueError(f"Missing fraud_scenario at row {index + 1}")

    # Chronological ordering is fixed before the 80/20 boundary is selected.
    ordered = sorted(
        rows,
        key=lambda row: (datetime.strptime(row["timestamp"], TIME_FORMAT), row.get("transaction_id", "")),
    )
    parsed, velocity = prior_sender_counts(ordered)
    split_index = int(len(ordered) * TRAIN_FRACTION)
    if split_index <= 0 or split_index >= len(ordered):
        raise ValueError("At least two transactions are required for an 80/20 chronological split")

    test_rows = ordered[split_index:]
    test_stamps = parsed[split_index:]
    test_velocity = velocity[split_index:]
    y_true, y_pred, scenarios = [], [], []

    for row, stamp, count in zip(test_rows, test_stamps, test_velocity):
        label = int(row["fraud_label"])
        # R004 is excluded because external kyc_level has no source-defined
        # mapping to the rule engine's Boolean kyc_verified input.
        tx = {
            "amount": float(row["amount"]),
            "hour_of_day": stamp.hour,
            "tx_count_7d": count,
            "kyc_verified": True,  # disables R004; does not assert KYC verification
        }
        rule_ids = [finding.rule_id for finding in check_rules(tx)]
        y_true.append(label)
        y_pred.append(int(bool(rule_ids)))
        scenarios.append(row["fraud_scenario"])

    overall = _binary_metrics(y_true, y_pred)
    by_scenario = {}
    for scenario in sorted(set(scenarios) - {"NORMAL"}):
        indices = [i for i, name in enumerate(scenarios) if name == scenario]
        positives = sum(y_true[i] for i in indices)
        true_positives = sum(y_true[i] == 1 and y_pred[i] == 1 for i in indices)
        false_positives = sum(y_true[i] == 0 and y_pred[i] == 1 for i in indices)
        by_scenario[scenario] = {
            "n": len(indices),
            "positive_labels": positives,
            "true_positives": true_positives,
            "false_positives": false_positives,
            "recall": round(true_positives / positives, 6) if positives else None,
            "ci95_wilson": wilson_interval(true_positives, positives),
        }

    return {
        "evaluation_type": "chronological 80/20 test-set deterministic rules only",
        "transactions_total": len(ordered),
        "training_period_transactions": split_index,
        "test_transactions": len(test_rows),
        "test_timestamp_start": test_rows[0]["timestamp"],
        "test_timestamp_end": test_rows[-1]["timestamp"],
        "test_positive_labels": sum(y_true),
        "test_negative_labels": len(y_true) - sum(y_true),
        "rules_included": ["R001", "R002", "R003", "R005", "R006"],
        "excluded_rule": "R004 KYC: external categorical kyc_level has no source-defined Boolean mapping",
        "threshold_tuning": "none",
        "temporal_feature": "sender-account transaction count in [t-7 days,t); only strictly earlier events count; same-timestamp and future rows excluded",
        "history_policy": "test-time features may use prior training-period events and earlier test events; labels are never used for feature generation",
        **overall,
        "per_scenario": by_scenario,
        "limitations": [
            "Synthetic dataset; not evidence of performance on real bank transactions.",
            "KYC rule R004 is excluded; this is not the full deployed rule set.",
            "The chronological split is a single descriptive holdout.",
            "The derived tx_count_7d distribution differs from the original model-training generator's independently random feature.",
            "Source timestamp timezone is unspecified; timestamp hours are used as supplied, not represented as UTC.",
        ],
    }


def audited_archive_hash(audit: dict):
    """Accept both the committed enriched audit schema and the raw audit output."""
    return audit.get("dataset", {}).get("archive_sha256") or audit.get("archive_sha256")


def load_transactions(archive_path: Path):
    with zipfile.ZipFile(archive_path) as archive:
        bad = archive.testzip()
        if bad:
            raise RuntimeError(f"ZIP integrity check failed: {bad}")
        matches = [name for name in archive.namelist() if name.endswith("/" + TX_FILE) or name == TX_FILE]
        if len(matches) != 1:
            raise RuntimeError(f"Expected exactly one {TX_FILE}; found {len(matches)}")
        with archive.open(matches[0]) as raw:
            import io
            return list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    args = parser.parse_args()
    archive_path = args.archive.resolve()
    result = calculate(load_transactions(archive_path))
    archive_hash = hashlib.sha256(archive_path.read_bytes()).hexdigest()

    # Keep the generated result self-identifying and consistent with the
    # committed audit record. Refuse to silently combine a different archive
    # with this dataset's checked-in audit metadata.
    audit_path = RESULTS / "data_audit.json"
    if audit_path.exists():
        audit = json.loads(audit_path.read_text(encoding="utf-8"))
        audited_hash = audited_archive_hash(audit)
        if audited_hash and audited_hash != archive_hash:
            raise RuntimeError(
                "Archive SHA-256 does not match results/data_audit.json; "
                "audit the new source archive separately before comparing results."
            )
        dataset_meta = audit.get("dataset", {})
        result["dataset"] = {
            "title": dataset_meta.get("title"),
            "doi": dataset_meta.get("doi"),
            "archive_sha256": archive_hash,
            "zip_integrity": "passed",
        }
    else:
        result["dataset"] = {
            "archive_sha256": archive_hash,
            "zip_integrity": "passed",
        }

    result["reproduction"] = {
        "archive_rows_audited": result["transactions_total"],
        "archive_sha256": archive_hash,
        "zip_integrity": "passed",
        "script_logic": (
            "same thresholds and input fields as Backend/ml/rule_engine.py; "
            "R004 disabled due undocumented KYC mapping"
        ),
        "test_negative_labels": result["test_negative_labels"],
        "rule_alert_count": result["confusion_matrix"]["fp"] + result["confusion_matrix"]["tp"],
    }
    RESULTS.mkdir(parents=True, exist_ok=True)
    output = RESULTS / "rule_only_metrics.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"Saved: {output}")


if __name__ == "__main__":
    main()
