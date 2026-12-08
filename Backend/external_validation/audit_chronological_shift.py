"""Audit chronological train/test covariate drift in the external dataset only.
Does not read IFCB-10K, model/SHAP artifacts, ChromaDB or Neo4j.
Run: python -m external_validation.audit_chronological_shift --archive /path/to/archive.zip
"""
import argparse, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

def psi_from_train_bins(train, test, bins=10):
    edges=np.unique(np.quantile(train, np.linspace(0,1,bins+1)))
    if len(edges)<3:
        edges=np.linspace(min(train.min(),test.min()),max(train.max(),test.max()),bins+1)
    edges[0],edges[-1]=-np.inf,np.inf
    p=np.histogram(train,bins=edges)[0]/len(train)
    q=np.histogram(test,bins=edges)[0]/len(test)
    eps=1e-6
    return float(np.sum((q-p)*np.log((q+eps)/(p+eps))))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--archive",required=True,type=Path)
    ap.add_argument("--output-dir",type=Path,default=Path("external_validation/results"))
    a=ap.parse_args()
    digest=hashlib.sha256(a.archive.read_bytes()).hexdigest()
    expected="6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b"
    if digest!=expected: raise ValueError(f"Archive SHA-256 mismatch: {digest}")
    with zipfile.ZipFile(a.archive) as z:
        bad=z.testzip()
        if bad: raise ValueError(f"Corrupt ZIP member: {bad}")
        names=[n for n in z.namelist() if n.endswith("/transactions.csv") or n=="transactions.csv"]
        if len(names)!=1: raise ValueError(f"Expected one transactions.csv, found {len(names)}")
        d=pd.read_csv(io.BytesIO(z.read(names[0])))
    d["timestamp"]=pd.to_datetime(d["timestamp"],errors="raise")
    d=d.sort_values(["timestamp","transaction_id"],kind="mergesort").reset_index(drop=True)
    split=int(len(d)*.8)
    if len(d)!=100057 or split!=80045: raise ValueError("Unexpected dataset size or split")
    # Count only events strictly earlier than the current timestamp, by sender.
    d["tx_count_7d_prior"]=0
    for _,idx in d.groupby("sender_account",sort=False).groups.items():
        pos=np.asarray(list(idx),dtype=int)
        ts=d.loc[pos,"timestamp"].astype("int64").to_numpy()
        lo=np.searchsorted(ts,ts-7*86400*10**9,side="left")
        hi=np.searchsorted(ts,ts,side="left")
        d.loc[pos,"tx_count_7d_prior"]=hi-lo
    d["hour_of_day"]=d.timestamp.dt.hour
    numeric=[]
    for col in ["amount","hour_of_day","tx_count_7d_prior"]:
        x=d.iloc[:split][col].astype(float).to_numpy()
        y=d.iloc[split:][col].astype(float).to_numpy()
        ks=ks_2samp(x,y)
        numeric.append({"feature":col,"train_mean":float(x.mean()),"test_mean":float(y.mean()),
          "train_median":float(np.median(x)),"test_median":float(np.median(y)),
          "train_n":len(x),"test_n":len(y),"psi_train_quantile_bins":psi_from_train_bins(x,y),
          "ks_statistic":float(ks.statistic),"ks_pvalue":float(ks.pvalue)})
    categorical=[]
    for col in ["transaction_type","channel","status"]:
        x=d.iloc[:split][col].fillna("<NA>").astype(str)
        y=d.iloc[split:][col].fillna("<NA>").astype(str)
        cats=sorted(set(x)|set(y))
        p=x.value_counts(normalize=True).reindex(cats,fill_value=0).to_numpy()
        q=y.value_counts(normalize=True).reindex(cats,fill_value=0).to_numpy()
        eps=1e-6
        categorical.append({"feature":col,"categories":len(cats),
          "psi":float(np.sum((q-p)*np.log((q+eps)/(p+eps))))})
    a.output_dir.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(numeric).to_csv(a.output_dir/"external_chronological_feature_shift.csv",index=False)
    pd.DataFrame(categorical).to_csv(a.output_dir/"external_chronological_categorical_shift.csv",index=False)
    result={"archive_sha256":digest,"rows":len(d),"train_rows":split,"test_rows":len(d)-split,
      "train_start":str(d.timestamp.iloc[0]),"train_end":str(d.timestamp.iloc[split-1]),
      "test_start":str(d.timestamp.iloc[split]),"test_end":str(d.timestamp.iloc[-1]),
      "numeric_features":numeric,"categorical_features":categorical,
      "scope":"External dataset chronological train/test drift only; not IFCB-versus-external and not frozen-model transfer."}
    (a.output_dir/"external_chronological_shift_summary.json").write_text(json.dumps(result,indent=2))
    print(json.dumps(result,indent=2))
if __name__=="__main__": main()
