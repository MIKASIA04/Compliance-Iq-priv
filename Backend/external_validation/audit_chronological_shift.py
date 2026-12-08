"""External dataset chronological train/test covariate drift audit only.
Does not read IFCB-10K, model/SHAP, ChromaDB or Neo4j.
Run: python -m external_validation.audit_chronological_shift --archive PATH_TO_ZIP
"""
import argparse, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import ks_2samp

def psi(x,y,bins=10):
    edges=np.unique(np.quantile(x,np.linspace(0,1,bins+1)))
    if len(edges)<3: edges=np.linspace(min(x.min(),y.min()),max(x.max(),y.max()),bins+1)
    edges[0],edges[-1]=-np.inf,np.inf
    p=np.histogram(x,bins=edges)[0]/len(x); q=np.histogram(y,bins=edges)[0]/len(y)
    e=1e-6
    return float(np.sum((q-p)*np.log((q+e)/(p+e))))

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--archive",required=True,type=Path)
    ap.add_argument("--output-dir",type=Path,default=Path("external_validation/results")); a=ap.parse_args()
    digest=hashlib.sha256(a.archive.read_bytes()).hexdigest()
    expected="6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b"
    if digest!=expected: raise ValueError("Dataset archive SHA-256 mismatch")
    with zipfile.ZipFile(a.archive) as z:
        if z.testzip(): raise ValueError("ZIP integrity failure")
        names=[n for n in z.namelist() if n.endswith("/transactions.csv") or n=="transactions.csv"]
        if len(names)!=1: raise ValueError("Expected exactly one transactions.csv")
        d=pd.read_csv(io.BytesIO(z.read(names[0])))
    d["timestamp"]=pd.to_datetime(d.timestamp,errors="raise")
    d=d.sort_values(["timestamp","transaction_id"],kind="mergesort").reset_index(drop=True)
    split=int(len(d)*.8)
    if len(d)!=100057 or split!=80045: raise ValueError("Unexpected dataset size or split")
    d["tx_count_7d_prior"]=0
    for _,idx in d.groupby("sender_account",sort=False).groups.items():
        pos=np.asarray(list(idx),dtype=int); ts=d.loc[pos,"timestamp"].astype("int64").to_numpy()
        lo=np.searchsorted(ts,ts-7*86400*10**9,side="left")
        hi=np.searchsorted(ts,ts,side="left")
        d.loc[pos,"tx_count_7d_prior"]=hi-lo
    d["hour_of_day"]=d.timestamp.dt.hour
    numeric=[]
    for c in ["amount","hour_of_day","tx_count_7d_prior"]:
        x=d.iloc[:split][c].astype(float).to_numpy(); y=d.iloc[split:][c].astype(float).to_numpy(); k=ks_2samp(x,y)
        numeric.append({"feature":c,"train_mean":float(x.mean()),"test_mean":float(y.mean()),
          "train_median":float(np.median(x)),"test_median":float(np.median(y)),
          "train_n":len(x),"test_n":len(y),"psi_train_quantile_bins":psi(x,y),
          "ks_statistic":float(k.statistic),"ks_pvalue":float(k.pvalue)})
    cats=[]
    for c in ["transaction_type","channel","status"]:
        x=d.iloc[:split][c].fillna("<NA>").astype(str); y=d.iloc[split:][c].fillna("<NA>").astype(str)
        labels=sorted(set(x)|set(y)); p=x.value_counts(normalize=True).reindex(labels,fill_value=0).to_numpy()
        q=y.value_counts(normalize=True).reindex(labels,fill_value=0).to_numpy(); e=1e-6
        cats.append({"feature":c,"categories":len(labels),"psi":float(np.sum((q-p)*np.log((q+e)/(p+e))))})
    a.output_dir.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(numeric).to_csv(a.output_dir/"external_chronological_feature_shift.csv",index=False)
    pd.DataFrame(cats).to_csv(a.output_dir/"external_chronological_categorical_shift.csv",index=False)
    out={"archive_sha256":digest,"rows":len(d),"train_rows":split,"test_rows":len(d)-split,
      "numeric_features":numeric,"categorical_features":cats,
      "scope":"External dataset chronological train/test drift only; not IFCB-versus-external or frozen-model transfer."}
    (a.output_dir/"external_chronological_shift_summary.json").write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
