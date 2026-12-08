#!/usr/bin/env python3
"""Recompute metrics from the independently checked external test prediction export.

Run from Backend:
  python -m external_validation.verify_prediction_export /path/to/external_test_predictions_verified.csv

This audits the prediction export; it does not train a model, load IFCB artifacts,
access IFCB-10K, Neo4j, or ChromaDB.
"""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd
from sklearn.metrics import average_precision_score, confusion_matrix, f1_score
from sklearn.metrics import precision_score, recall_score, roc_auc_score

EXPECTED_ROWS = 20012
EXPECTED_POSITIVES = 682
EXPECTED_SHA256 = "8384f2c2f3aa334f427f9127e7c7de92837ec66d84dbf102c257383f16950179"
THRESHOLD = 0.50
SCENARIOS = (
    "ACCOUNT_TAKEOVER", "HIGH_VELOCITY", "SHARED_DEVICE_MULE",
    "SMURFING", "MERCHANT_FRAUD", "CIRCULAR_TRANSFER",
)
MODELS = {
    "four_feature_external_only_baseline": (
        "four_feature_external_only_baseline_probability",
        "four_feature_external_only_baseline_prediction_at_0_50",
    ),
    "18_prior_only_temporal_network_features": (
        "18_prior_only_temporal_network_features_probability",
        "18_prior_only_temporal_network_features_prediction_at_0_50",
    ),
}


def evaluate(frame, probability_col, prediction_col):
    y = frame["fraud_label"].astype(int).to_numpy()
    probability = frame[probability_col].astype(float).to_numpy()
    prediction = frame[prediction_col].astype(int).to_numpy()
    if not set(pd.unique(prediction)).issubset({0, 1}):
        raise ValueError(f"{prediction_col} must contain only 0/1")
    if not set(pd.unique(y)).issubset({0, 1}):
        raise ValueError("fraud_label must contain only 0/1")
    if not pd.Series(probability).between(0, 1).all():
        raise ValueError(f"{probability_col} must be within [0,1]")
    expected_prediction = (probability >= THRESHOLD).astype(int)
    if not (prediction == expected_prediction).all():
        raise ValueError(f"{prediction_col} does not match probability threshold {THRESHOLD}")
    tn, fp, fn, tp = confusion_matrix(y, prediction, labels=[0, 1]).ravel()
    scenarios = {}
    for name in SCENARIOS:
        mask = frame["fraud_scenario"].eq(name).to_numpy()
        positives = int(y[mask].sum())
        true_positives = int(((y == 1) & (prediction == 1) & mask).sum())
        scenarios[name] = {
            "positive_labels": positives,
            "true_positives": true_positives,
            "recall": true_positives / positives if positives else None,
        }
    return {
        "confusion_matrix": {
            "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)
        },
        "precision": float(precision_score(y, prediction, zero_division=0)),
        "recall": float(recall_score(y, prediction, zero_division=0)),
        "f1": float(f1_score(y, prediction, zero_division=0)),
        "false_positive_rate": float(fp / (fp + tn)),
        "roc_auc": float(roc_auc_score(y, probability)),
        "pr_auc": float(average_precision_score(y, probability)),
        "scenario_recall": scenarios,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    raw = args.csv.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"Prediction export SHA-256 mismatch: {digest}")
    frame = pd.read_csv(args.csv)
    required = {"transaction_id", "timestamp", "fraud_label", "fraud_scenario"}
    for probability_col, prediction_col in MODELS.values():
        required.update((probability_col, prediction_col))
    missing = sorted(required - set(frame.columns))
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    if len(frame) != EXPECTED_ROWS:
        raise ValueError(f"Expected {EXPECTED_ROWS} rows; got {len(frame)}")
    if frame["transaction_id"].isna().any() or frame["transaction_id"].nunique() != EXPECTED_ROWS:
        raise ValueError("Transaction IDs must be present and unique")
    if int(frame["fraud_label"].sum()) != EXPECTED_POSITIVES:
        raise ValueError(f"Expected {EXPECTED_POSITIVES} positive labels")
    timestamps = pd.to_datetime(frame["timestamp"], errors="raise")
    if not timestamps.is_monotonic_increasing:
        raise ValueError("Prediction export is not chronologically sorted")

    result = {
        "export": {
            "filename": args.csv.name,
            "sha256": digest,
            "rows": len(frame),
            "unique_transaction_ids": int(frame["transaction_id"].nunique()),
            "positive_labels": int(frame["fraud_label"].sum()),
            "first_timestamp": str(timestamps.iloc[0]),
            "last_timestamp": str(timestamps.iloc[-1]),
            "threshold": 0.50,
        },
        "models": {
            name: evaluate(frame, probability_col, prediction_col)
            for name, (probability_col, prediction_col) in MODELS.items()
        },
        "scope": "External-only holdout audit; no frozen IFCB model, IFCB-10K, Neo4j or ChromaDB.",
    }
    rendered = json.dumps(result, indent=2, sort_keys=True)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
