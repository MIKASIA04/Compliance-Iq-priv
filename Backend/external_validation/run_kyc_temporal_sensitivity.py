"""External-only chronological KYC proxy sensitivity; never loads frozen artifacts."""
import argparse, io, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from xgboost import XGBClassifier
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score, average_precision_score

def metrics(y, pred, prob):
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0, 1]).ravel()
    return {"n": len(y), "positive": int(y.sum()), "TP": int(tp), "FP": int(fp),
            "FN": int(fn), "TN": int(tn),
            "precision": float(precision_score(y, pred, zero_division=0)),
            "recall": float(recall_score(y, pred, zero_division=0)),
            "f1": float(f1_score(y, pred, zero_division=0)),
            "fpr": float(fp / (fp + tn)) if fp + tn else 0.0,
            "roc_auc": float(roc_auc_score(y, prob)),
            "pr_auc": float(average_precision_score(y, prob))}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset-zip", required=True)
    ap.add_argument("--output", default="kyc_temporal_sensitivity.json")
    args = ap.parse_args()
    with zipfile.ZipFile(args.dataset_zip) as z:
        root = next(n.split("/")[0] + "/" for n in z.namelist() if n.endswith("transactions.csv"))
        tx = pd.read_csv(io.BytesIO(z.read(root + "transactions.csv")), parse_dates=["timestamp"])
        customers = pd.read_csv(io.BytesIO(z.read(root + "customers.csv")))
        accounts = pd.read_csv(io.BytesIO(z.read(root + "accounts.csv")))
    link = accounts[["account_id", "customer_id"]].merge(
        customers[["customer_id", "kyc_level"]], on="customer_id", validate="many_to_one")
    tx["kyc_level"] = tx.sender_account.map(link.set_index("account_id").kyc_level)
    tx["hour_of_day"] = tx.timestamp.dt.hour
    tx = tx.sort_values(["sender_account", "timestamp", "transaction_id"]).reset_index(drop=True)
    counts = np.zeros(len(tx), dtype=np.int32)
    for _, idx in tx.groupby("sender_account", sort=False).groups.items():
        g = tx.loc[idx].set_index("timestamp")
        counts[np.asarray(list(idx), dtype=int)] = g.transaction_id.rolling(
            "7D", closed="left").count().fillna(0).astype(np.int32).to_numpy()
    tx["tx_count_7d"] = counts
    boundary = tx.timestamp.quantile(.8)
    train = tx.timestamp.lt(boundary).to_numpy()
    test = ~train
    y = tx.fraud_label.astype(int).to_numpy()
    scenarios = {
        "A_Full_verified_other_levels_unverified": tx.kyc_level.eq("Full").astype(int).to_numpy(),
        "B_Full_and_Partial_verified": tx.kyc_level.isin(["Full", "Partial"]).astype(int).to_numpy()
    }
    out = {"split_boundary": str(boundary), "train_rows": int(train.sum()),
           "test_rows": int(test.sum()),
           "interpretation": "External-only XGBoost temporal baseline. KYC mappings are hypothetical proxy sensitivity scenarios, not source-confirmed semantics. Not frozen IFCB model transfer.",
           "results": {}}
    for name, kyc in scenarios.items():
        X = tx[["amount", "hour_of_day", "tx_count_7d"]].copy()
        X["kyc_verified"] = kyc
        positives = max(int(y[train].sum()), 1)
        model = XGBClassifier(n_estimators=250, max_depth=5, learning_rate=.05,
            subsample=.85, colsample_bytree=.9, reg_lambda=1,
            scale_pos_weight=(int(train.sum()) - positives) / positives,
            eval_metric="logloss", random_state=42, n_jobs=4)
        model.fit(X.loc[train], y[train])
        prob = model.predict_proba(X.loc[test])[:, 1]
        pred = (prob >= .5).astype(int)
        out["results"][name] = {"metrics": metrics(y[test], pred, prob),
            "feature_importance": dict(zip(X.columns, map(float, model.feature_importances_)))}
    Path(args.output).write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
