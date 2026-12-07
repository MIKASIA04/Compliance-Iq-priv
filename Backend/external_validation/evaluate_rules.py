#!/usr/bin/env python3
"""Evaluate only the existing deterministic rule engine on an external ZIP.

Run from Backend/: python -m external_validation.evaluate_rules --archive PATH
This script does not load model.pkl/SHAP, access IFCB-10K, or connect to Neo4j/ChromaDB.
"""
from __future__ import annotations
import argparse
import bisect
import csv
import json
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from ml.rule_engine import check_rules

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
TX_FILE = "transactions.csv"
TIME_FORMAT = "%Y-%m-%d %H:%M:%S"


def wilson_interval(successes: int, total: int, z: float = 1.959963984540054):
    if total == 0:
        return [None, None]
    p = successes / total
    den = 1 + z * z / total
    center = (p + z * z / (2 * total)) / den
    half = z * ((p * (1 - p) / total + z * z / (4 * total * total)) ** 0.5) / den
    return [round(center - half, 6), round(center + half, 6)]


def prior_sender_counts(rows):
    parsed = [datetime.strptime(row["timestamp"], TIME_FORMAT) for row in rows]
    history = defaultdict(list)
    for row, stamp in zip(rows, parsed):
        history[row["sender_account"]].append(stamp)
    for stamps in history.values():
        stamps.sort()
    counts = []
    window = timedelta(days=7)
    for row, stamp in zip(rows, parsed):
        stamps = history[row["sender_account"]]
        left = bisect.bisect_left(stamps, stamp - window)
        right = bisect.bisect_left(stamps, stamp)
        counts.append(right - left)
    return parsed, counts


def calculate(rows):
    parsed, velocity = prior_sender_counts(rows)
    y_true, y_pred, scenarios = [], [], []
    for row, stamp, count in zip(rows, parsed, velocity):
        label = int(row["fraud_label"])
        # KYC rule R004 is deliberately excluded. The dataset's categorical
        # kyc_level has no source-defined boolean verified/unverified mapping.
        tx = {
            "amount": float(row["amount"]),
            "hour_of_day": stamp.hour,
            "tx_count_7d": count,
            "kyc_verified": True,  # disables R004; NOT a claim of verified KYC
        }
        rule_ids = [finding.rule_id for finding in check_rules(tx)]
        y_true.append(label)
        y_pred.append(int(bool(rule_ids)))
        scenarios.append(row["fraud_scenario"])

    tp = sum(t == 1 and p == 1 for t, p in zip(y_true, y_pred))
    fp = sum(t == 0 and p == 1 for t, p in zip(y_true, y_pred))
    fn = sum(t == 1 and p == 0 for t, p in zip(y_true, y_pred))
    tn = sum(t == 0 and p == 0 for t, p in zip(y_true, y_pred))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    fpr = fp / (fp + tn) if fp + tn else 0.0
    specificity = tn / (tn + fp) if tn + fp else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0

    by_scenario = {}
    for scenario in sorted(set(scenarios) - {"NORMAL"}):
        indices = [i for i, name in enumerate(scenarios) if name == scenario]
        n = len(indices)
        detected = sum(y_pred[i] for i in indices)
        by_scenario[scenario] = {
            "n": n,
            "detected": detected,
            "recall": round(detected / n, 6) if n else None,
            "ci95_wilson": wilson_interval(detected, n),
        }

    return {
        "evaluation_type": "full-cohort deterministic rules only",
        "transactions": len(rows),
        "positive_labels": sum(y_true),
        "negative_labels": len(y_true) - sum(y_true),
        "rules": ["R001", "R002", "R003", "R005", "R006"],
        "excluded_rule": "R004 KYC: categorical external levels are not mapped to boolean",
        "threshold_tuning": "none",
        "tx_count_7d": "strictly prior sender-account transactions in [t-7 days,t); same-timestamp and future rows excluded",
        "confusion_matrix": {"tn": tn, "fp": fp, "fn": fn, "tp": tp},
        "metrics": {
            "precision": {"value": round(precision, 6), "ci95_wilson": wilson_interval(tp, tp + fp), "numerator": tp, "denominator": tp + fp},
            "recall": {"value": round(recall, 6), "ci95_wilson": wilson_interval(tp, tp + fn), "numerator": tp, "denominator": tp + fn},
            "f1": round(f1, 6),
            "false_positive_rate": {"value": round(fpr, 6), "ci95_wilson": wilson_interval(fp, fp + tn), "numerator": fp, "denominator": fp + tn},
            "specificity": round(specificity, 6),
        },
        "per_scenario_recall": by_scenario,
        "limitations": [
            "Synthetic dataset; not evidence of performance on real bank transactions.",
            "KYC rule R004 is excluded; this is not the full deployed rule set.",
            "This is a full-cohort descriptive evaluation, not a held-out test split.",
            "The derived chronological tx_count_7d differs from the original model-training generator's independently random feature.",
            "Source timestamp timezone is unspecified.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    args = parser.parse_args()
    with zipfile.ZipFile(args.archive) as archive:
        bad = archive.testzip()
        if bad:
            raise RuntimeError(f"ZIP integrity check failed: {bad}")
        matches = [name for name in archive.namelist() if name.endswith("/" + TX_FILE) or name == TX_FILE]
        if len(matches) != 1:
            raise RuntimeError(f"Expected exactly one {TX_FILE}; found {len(matches)}")
        with archive.open(matches[0]) as raw:
            import io
            rows = list(csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")))
    result = calculate(rows)
    RESULTS.mkdir(parents=True, exist_ok=True)
    output = RESULTS / "rule_only_metrics.json"
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    print(f"Saved: {output}")


if __name__ == "__main__":
    main()
