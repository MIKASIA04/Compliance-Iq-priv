"""Read-only frozen IFCB model sensitivity run on the independent Mendeley dataset.

Runs two explicitly labelled slices:
1) Full-KYC-only sensitivity slice (Partial/Minimal excluded; kyc_verified=1).
2) Exploratory proxy on all rows (Full=1, Partial/Minimal=0).

Neither is represented as definitive transfer validation. The model and SHAP
pickle files are opened read-only; this script never trains or serializes them.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import zipfile
from collections import defaultdict, deque
from pathlib import Path
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd
import requests
from sklearn.metrics import (
    average_precision_score, confusion_matrix, f1_score, precision_score,
    recall_score, roc_auc_score,
)

EXPECTED_ARCHIVE_SHA256 = "6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b"
DATASET_ID = "wsc4tkgk26"
DATASET_VERSION = "1"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def download_dataset(destination: Path) -> Path:
    """Fetch the published version-1 archive using Mendeley Data's public API."""
    api = f"https://api.data.mendeley.com/datasets/{DATASET_ID}/zip?version={DATASET_VERSION}"
    token = os.environ.get("MENDELEY_ACCESS_TOKEN")
    if not token:
        raise RuntimeError("MENDELEY_ACCESS_TOKEN is required for the authenticated Mendeley Data ZIP API; provide the audited archive with --dataset-zip for offline runs.")
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(api, headers=headers, timeout=60)
    if response.status_code == 401:
        raise RuntimeError("Mendeley rejected MENDELEY_ACCESS_TOKEN (HTTP 401); refresh the OAuth2 token or provide --dataset-zip.")
    response.raise_for_status()
    metadata = response.json()
    if metadata.get("status") == "IN_PROGRESS":
        for _ in range(30):
            time.sleep(10)
            response = requests.get(api, headers=headers, timeout=60)
            response.raise_for_status()
            metadata = response.json()
            if metadata.get("status") != "IN_PROGRESS":
                break
    download_url = metadata.get("url")
    if not download_url:
        raise RuntimeError(f"Mendeley archive URL unavailable: {metadata}")
    with requests.get(download_url, stream=True, timeout=120) as r:
        r.raise_for_status()
        with destination.open("wb") as out:
            for chunk in r.iter_content(1024 * 1024):
                if chunk:
                    out.write(chunk)
    actual = sha256(destination)
    if actual != EXPECTED_ARCHIVE_SHA256:
        raise RuntimeError(f"Archive SHA-256 mismatch: {actual}")
    return destination


def locate_csv(zf: zipfile.ZipFile, suffix: str) -> str:
    matches = [n for n in zf.namelist() if n.lower().endswith("/" + suffix.lower())]
    if len(matches) != 1:
        raise RuntimeError(f"Expected one {suffix}, found {matches}")
    return matches[0]


def build_prior_counts(tx: pd.DataFrame) -> pd.Series:
    """Strictly prior sender transactions in [t-7d,t); simultaneous rows excluded."""
    result = pd.Series(index=tx.index, dtype="int64")
    window = pd.Timedelta(days=7)
    for _, group in tx.groupby("sender_account", sort=False):
        group = group.sort_values(["timestamp", "transaction_id"], kind="mergesort")
        q: deque = deque()
        rows = list(group.itertuples())
        i = 0
        while i < len(rows):
            ts = rows[i].timestamp
            while q and q[0] < ts - window:
                q.popleft()
            j = i
            while j < len(rows) and rows[j].timestamp == ts:
                result.at[rows[j].Index] = len(q)
                j += 1
            # Add all transactions at this timestamp only after assigning counts.
            for k in range(i, j):
                q.append(rows[k].timestamp)
            i = j
    return result.astype("int64")


def score_slice(model, frame: pd.DataFrame, label: str, mapping: str) -> dict:
    features = frame[["amount", "hour_of_day", "tx_count_7d", "kyc_verified"]].copy()
    probabilities = model.predict_proba(features)
    classes = list(model.classes_)
    if 1 not in classes:
        raise RuntimeError(f"Positive class 1 absent from model classes: {classes}")
    scores = probabilities[:, classes.index(1)]
    y = frame["fraud_label"].astype(int).to_numpy()
    pred = (scores >= 0.40).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return {
        "slice": label,
        "kyc_mapping": mapping,
        "n": int(len(frame)),
        "positives": int(y.sum()),
        "threshold": 0.40,
        "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
        "precision": float(precision_score(y, pred, zero_division=0)),
        "recall": float(recall_score(y, pred, zero_division=0)),
        "f1": float(f1_score(y, pred, zero_division=0)),
        "false_positive_rate": float(fp / (fp + tn)) if fp + tn else None,
        "roc_auc": float(roc_auc_score(y, scores)) if len(np.unique(y)) == 2 else None,
        "pr_auc": float(average_precision_score(y, scores)) if len(np.unique(y)) == 2 else None,
        "score_mean": float(np.mean(scores)),
        "score_std": float(np.std(scores)),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--dataset-zip", type=Path, default=None)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    archive = args.dataset_zip or (args.output.parent / "mendeley_dataset_v1.zip")
    if not archive.exists():
        download_dataset(archive)
    actual_sha = sha256(archive)
    if actual_sha != EXPECTED_ARCHIVE_SHA256:
        raise RuntimeError(f"Archive SHA-256 mismatch: {actual_sha}")

    with zipfile.ZipFile(archive) as zf:
        tx = pd.read_csv(zf.open(locate_csv(zf, "transactions.csv")))
        accounts = pd.read_csv(zf.open(locate_csv(zf, "accounts.csv")), usecols=["account_id", "customer_id"])
        customers = pd.read_csv(zf.open(locate_csv(zf, "customers.csv")), usecols=["customer_id", "kyc_level"])

    tx["timestamp"] = pd.to_datetime(tx["timestamp"], errors="raise")
    tx = tx.sort_values(["timestamp", "transaction_id"], kind="mergesort").reset_index(drop=True)
    account_kyc = accounts.merge(customers, on="customer_id", how="left", validate="many_to_one")
    tx = tx.merge(account_kyc[["account_id", "kyc_level"]], left_on="sender_account",
                  right_on="account_id", how="left", validate="many_to_one")
    if tx["kyc_level"].isna().any():
        raise RuntimeError("Unmapped sender-account KYC values found")
    if set(tx["kyc_level"].unique()) != {"Full", "Partial", "Minimal"}:
        raise RuntimeError(f"Unexpected KYC categories: {sorted(tx['kyc_level'].dropna().unique())}")
    tx["hour_of_day"] = tx["timestamp"].dt.hour
    tx["tx_count_7d"] = build_prior_counts(tx)
    tx["amount"] = pd.to_numeric(tx["amount"], errors="raise")
    tx["fraud_label"] = pd.to_numeric(tx["fraud_label"], errors="raise").astype(int)

    # Keep the exact chronological 80/20 row split used in the external benchmark.
    split = int(len(tx) * 0.80)
    test = tx.iloc[split:].copy()
    if test["fraud_label"].nunique() != 2:
        raise RuntimeError("Chronological test split does not contain both classes")

    import pickle
    with args.model.open("rb") as stream:
        model = pickle.load(stream)

    # Strictest usable slice: only explicitly Full-KYC senders, no invented
    # false value for Partial/Minimal. This is a conditional subset result.
    full = test.loc[test["kyc_level"].eq("Full")].copy()
    full["kyc_verified"] = 1
    full_result = score_slice(
        model, full, "full_kyc_only_test_subset",
        "Full=1; Partial/Minimal excluded (conditional subset, not population transfer)",
    )

    # User-approved proxy sensitivity: explicit assumption, all KYC categories.
    proxy = test.copy()
    proxy["kyc_verified"] = proxy["kyc_level"].map({"Full": 1, "Partial": 0, "Minimal": 0})
    if proxy["kyc_verified"].isna().any():
        raise RuntimeError("Proxy KYC mapping left missing values")
    proxy_result = score_slice(
        model, proxy, "all_test_rows_exploratory_proxy",
        "Exploratory assumption: Full=1; Partial=0; Minimal=0",
    )

    payload = {
        "status": "completed_exploratory_frozen_model_sensitivity",
        "dataset": {
            "doi": "10.17632/wsc4tkgk26.1",
            "version": 1,
            "archive_sha256": actual_sha,
            "synthetic": True,
            "test_rows": int(len(test)),
            "test_positive_labels": int(test["fraud_label"].sum()),
            "timezone": "unspecified; hour derived as stored",
        },
        "frozen_model": {
            "path": str(args.model),
            "sha256": sha256(args.model),
            "feature_order": ["amount", "hour_of_day", "tx_count_7d", "kyc_verified"],
            "class_order": [int(x) for x in model.classes_],
            "threshold": 0.40,
            "model_was_not_retrained_or_serialized": True,
        },
        "feature_caveats": {
            "hour_of_day": "Extracted from timezone-unspecified timestamps.",
            "tx_count_7d": "Strictly prior sender-account events in [t-7d,t); differs from independently sampled IFCB feature.",
            "kyc": "Full-only subset and exploratory proxy are sensitivity analyses, not source-confirmed semantic equivalence.",
        },
        "results": [full_result, proxy_result],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
