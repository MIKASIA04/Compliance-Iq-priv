#!/usr/bin/env python3
"""Reproducible external-only temporal benchmark.

This is a NEW experiment; it does not claim to reproduce historical saved
metrics. It never reads IFCB-10K or loads the frozen ComplianceIQ artifacts.
Run: python run_reproducible_benchmark.py --archive /path/to/dataset.zip
"""
from __future__ import annotations
import argparse, bisect, collections, hashlib, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from xgboost import XGBClassifier
from sklearn.metrics import (average_precision_score, confusion_matrix,
    f1_score, precision_score, recall_score, roc_auc_score)

EXPECTED_SHA256 = "6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b"
FEATURES_18 = [
    "sender_count_7d", "sender_amount_sum_7d", "sender_unique_receivers_7d",
    "sender_unique_devices_7d", "sender_unique_ips_7d", "receiver_count_7d",
    "receiver_unique_senders_7d", "receiver_amount_sum_7d", "sender_count_30d",
    "sender_unique_receivers_30d", "receiver_unique_senders_30d",
    "device_count_30d", "device_unique_senders_30d", "device_unique_accounts_30d",
    "ip_count_30d", "ip_unique_senders_30d", "ip_unique_accounts_30d",
    "sender_receiver_pair_count_30d",
]
BASE_FEATURES = ["amount", "hour_of_day", "sender_count_7d", "sender_amount_sum_7d"]


def load_transactions(archive_path: Path) -> pd.DataFrame:
    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"Archive SHA-256 mismatch: {digest}")
    with zipfile.ZipFile(archive_path) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"ZIP integrity failure: {bad}")
        matches = [n for n in archive.namelist() if n.endswith("/transactions.csv") or n == "transactions.csv"]
        if len(matches) != 1:
            raise ValueError(f"Expected exactly one transactions.csv; found {len(matches)}")
        import io
        frame = pd.read_csv(io.BytesIO(archive.read(matches[0])))
    required = {"transaction_id", "timestamp", "sender_account", "receiver_account",
                "merchant_id", "amount", "device_id", "ip_id", "fraud_label", "fraud_scenario"}
    missing = required - set(frame.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if frame.transaction_id.isna().any() or frame.transaction_id.duplicated().any():
        raise ValueError("Transaction IDs must be present and unique")
    frame["timestamp"] = pd.to_datetime(frame.timestamp, errors="raise")
    frame["amount"] = pd.to_numeric(frame.amount, errors="raise")
    if not np.isfinite(frame.amount).all() or (frame.amount <= 0).any():
        raise ValueError("Amounts must be finite and positive")
    if not set(frame.fraud_label.unique()).issubset({0, 1}):
        raise ValueError("fraud_label must be binary")
    if frame[["timestamp", "sender_account", "fraud_scenario"]].isna().any().any():
        raise ValueError("Timestamp, sender_account and fraud_scenario must be present")
    return frame.sort_values(["timestamp", "transaction_id"], kind="mergesort").reset_index(drop=True)


def prior_network_features(frame: pd.DataFrame) -> pd.DataFrame:
    """18 features from strictly earlier transactions; same-time rows excluded.

    Event tuples: (timestamp_ns, amount, counterpart, device, ip, sender).
    Failed/reversed rows are included as observed activity; labels are never read.
    """
    maps = {k: collections.defaultdict(list) for k in
            ["s7", "s30", "r7", "r30", "d30", "i30", "pair30"]}
    values = np.zeros((len(frame), 18), dtype=np.float32)
    for idx, row in enumerate(frame.itertuples(index=False)):
        ts, amount = int(row.timestamp.value), float(row.amount)
        sender, receiver, device, ip = row.sender_account, row.receiver_account, row.device_id, row.ip_id

        def window(items, days):
            cutoff = ts - days * 86400 * 10**9
            # Event lists are appended in timestamp order. Bisect directly on
            # tuple keys to avoid rebuilding an O(history) timestamp list for
            # every transaction (which made feature generation quadratic).
            lo = bisect.bisect_left(items, (cutoff,))
            hi = bisect.bisect_left(items, (ts,))
            return items[lo:hi]

        s7, s30 = window(maps["s7"][sender], 7), window(maps["s30"][sender], 30)
        r7 = window(maps["r7"][receiver], 7) if pd.notna(receiver) and receiver else []
        r30 = window(maps["r30"][receiver], 30) if pd.notna(receiver) and receiver else []
        d30 = window(maps["d30"][device], 30) if pd.notna(device) and device else []
        i30 = window(maps["i30"][ip], 30) if pd.notna(ip) and ip else []
        pair = window(maps["pair30"][(sender, receiver)], 30) if pd.notna(receiver) and receiver else []
        values[idx] = [
            len(s7), sum(e[1] for e in s7),
            len({e[2] for e in s7 if pd.notna(e[2]) and e[2]}),
            len({e[3] for e in s7 if pd.notna(e[3]) and e[3]}),
            len({e[4] for e in s7 if pd.notna(e[4]) and e[4]}),
            len(r7), len({e[2] for e in r7 if pd.notna(e[2]) and e[2]}), sum(e[1] for e in r7),
            len(s30), len({e[2] for e in s30 if pd.notna(e[2]) and e[2]}),
            len({e[2] for e in r30 if pd.notna(e[2]) and e[2]}), len(d30),
            len({e[2] for e in d30 if pd.notna(e[2]) and e[2]}),
            len({account for e in d30 for account in (e[5], e[6]) if pd.notna(account) and account}),
            len(i30), len({e[2] for e in i30 if pd.notna(e[2]) and e[2]}),
            len({account for e in i30 for account in (e[5], e[6]) if pd.notna(account) and account}), len(pair),
        ]
        event = (ts, amount, receiver, device, ip, sender, receiver)
        maps["s7"][sender].append(event)
        maps["s30"][sender].append(event)
        if pd.notna(receiver) and receiver:
            maps["r7"][receiver].append((ts, amount, sender, device, ip, sender))
            maps["r30"][receiver].append((ts, amount, sender, device, ip, sender))
            maps["pair30"][(sender, receiver)].append(event)
        if pd.notna(device) and device:
            maps["d30"][device].append((ts, amount, sender, device, ip, sender, receiver))
        if pd.notna(ip) and ip:
            maps["i30"][ip].append((ts, amount, sender, device, ip, sender, receiver))
    return pd.DataFrame(values, columns=FEATURES_18)


def train_and_score(X_train, y_train, X_test, y_test, name):
    model = XGBClassifier(
        n_estimators=350, max_depth=6, learning_rate=0.05,
        subsample=0.85, colsample_bytree=0.9, min_child_weight=3,
        reg_lambda=2, objective="binary:logistic", eval_metric="logloss",
        tree_method="hist", n_jobs=4, random_state=42,
    )
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= 0.5).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, predictions, labels=[0, 1]).ravel()
    metrics = {
        "experiment": name, "threshold": 0.5,
        "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
        "precision": float(precision_score(y_test, predictions, zero_division=0)),
        "recall": float(recall_score(y_test, predictions, zero_division=0)),
        "f1": float(f1_score(y_test, predictions, zero_division=0)),
        "false_positive_rate": float(fp / (fp + tn)) if fp + tn else None,
        "roc_auc": float(roc_auc_score(y_test, probabilities)),
        "pr_auc": float(average_precision_score(y_test, probabilities)),
    }
    return metrics, predictions, probabilities


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("external_benchmark_results.json"))
    parser.add_argument("--predictions", type=Path, default=Path("external_test_predictions.csv"))
    args = parser.parse_args()
    digest = hashlib.sha256(args.archive.read_bytes()).hexdigest()
    frame = load_transactions(args.archive)
    features = prior_network_features(frame)
    y = frame.fraud_label.astype(int).to_numpy()
    split = int(len(frame) * 0.8)
    if split <= 0 or split >= len(frame) or y[split:].sum() == 0:
        raise ValueError("Invalid chronological split or no positive test labels")
    baseline = pd.DataFrame({
        "amount": frame.amount.to_numpy(),
        "hour_of_day": frame.timestamp.dt.hour.to_numpy(),
        "sender_count_7d": features.sender_count_7d.to_numpy(),
        "sender_amount_sum_7d": features.sender_amount_sum_7d.to_numpy(),
    })
    results = []
    for name, matrix in [("four_feature_external_only_baseline", baseline),
                         ("18_prior_only_temporal_network_features", features)]:
        metrics, predictions, probabilities = train_and_score(
            matrix.iloc[:split], y[:split], matrix.iloc[split:], y[split:], name
        )
        scenarios = {}
        test_scenarios = frame.fraud_scenario.iloc[split:].reset_index(drop=True)
        for scenario in sorted(set(test_scenarios) - {"NORMAL"}):
            mask = (test_scenarios == scenario).to_numpy() & (y[split:] == 1)
            count = int(mask.sum())
            scenarios[scenario] = {
                "positive_labels": count,
                "true_positives": int(predictions[mask].sum()),
                "recall": float(predictions[mask].mean()) if count else None,
            }
        metrics["scenario_recall"] = scenarios
        metrics["feature_names"] = BASE_FEATURES if name.startswith("four") else FEATURES_18
        results.append(metrics)
        if "prediction_rows" not in locals():
            prediction_rows = pd.DataFrame({
                "transaction_id": frame.transaction_id.iloc[split:].to_numpy(),
                "timestamp": frame.timestamp.iloc[split:].astype(str).to_numpy(),
                "fraud_label": y[split:],
                "fraud_scenario": test_scenarios.to_numpy(),
            })
        prediction_rows[f"{name}_probability"] = probabilities
        prediction_rows[f"{name}_prediction_at_0_50"] = predictions
    payload = {
        "dataset": {
            "title": "Multi-Dimensional Banking Dataset for Fraud Research",
            "doi": "10.17632/wsc4tkgk26.1",
            "archive_sha256": digest, "transactions": len(frame),
            "fraud_labels": int(y.sum()), "currency": "INR",
        },
        "protocol": {
            "type": "new external-only experiment; not a reproduction of historical saved metrics",
            "split": "chronological 80/20; sort timestamp then transaction_id",
            "train_rows": split, "test_rows": len(frame) - split,
            "test_positive_labels": int(y[split:].sum()),
            "threshold": 0.5, "random_state": 42,
            "history": "features use only strictly earlier rows; same-timestamp and future rows excluded; test features may use prior train/test transaction events; no labels used",
            "kyc": "excluded from these experiments; no binary mapping is defined by source",
            "limitations": [
                "Synthetic data, not real bank operational records.",
                "External-only training/testing; not frozen IFCB model transfer.",
                "Transaction hours use source timestamps whose timezone is unspecified.",
                "Failed and reversed transactions are included in historical activity counts.",
                "Single chronological holdout; no threshold tuning or repeated-seed uncertainty analysis.",
                "18-feature model is an XGBoost model with temporal network-derived features, not a GNN.",
            ],
        },
        "results": results,
    }
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))
    print(f"Saved {args.output}")
    prediction_rows.to_csv(args.predictions, index=False)
    print(f"Saved {args.predictions}")


if __name__ == "__main__":
    main()
