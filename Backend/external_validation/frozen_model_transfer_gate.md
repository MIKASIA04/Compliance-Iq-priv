# Frozen-model external transfer: feasibility and execution gate

Status: **exploratory KYC sensitivity run completed; definitive transfer remains blocked**  
Last reviewed: 8 December 2026

## Protected artifacts

The committed IFCB artifacts are read-only inputs for this work:

- `Backend/ml/model.pkl` — Git blob SHA `de4dd9226adc682b1b2f06c55cab603e81ca9f79`
- `Backend/ml/shap_explainer.pkl` — Git blob SHA `cd82b0f4c1de65d2e42eff8adc841358d7048d4a`

Do not retrain, replace, rewrite, or reserialize either artifact. The model's expected feature order in `Backend/ml/pipeline.py` is `amount`, `hour_of_day`, `tx_count_7d`, `kyc_verified`.

## Original training dataset preservation

The original training dataset is also a protected, read-only artifact:

- `Backend/dataset/transactions.csv` — Git blob SHA `63eaea6d3c58efe8a3682fd92cd9e84fb9492d9f`

This SHA was checked on the current backend-hardening branch on 8 December 2026. The current backend PR and external-validation PR changed-file lists do not include this dataset. The model and SHAP artifact Git blob SHAs remain `de4dd9226adc682b1b2f06c55cab603e81ca9f79` and `cd82b0f4c1de65d2e42eff8adc841358d7048d4a`, respectively.

All transfer diagnostics must operate on the separate external archive or disposable derived files. Do not regenerate, overwrite, normalize in place, or commit a modified copy over the original dataset. Any future training-data inspection must be read-only; any transformed analysis copy must be written outside `Backend/dataset/`.

## Feature-by-feature transfer validity

| Model input | Candidate external construction | Decision |
|---|---|---|
| `amount` | External transaction amount in INR | Usable after confirming numeric parsing and no missing/invalid values |
| `hour_of_day` | Hour extracted from transaction timestamp | Technically derivable, but publisher timezone is unspecified; record this as a limitation and do not describe it as local Indian time |
| `tx_count_7d` | Count of strictly prior sender-account transactions in [t-7 days,t) | Technically derivable without label leakage; not distribution-equivalent to the IFCB feature, which the original training generator sampled independently |
| `kyc_verified` | External customer `kyc_level` values Full/Partial/Minimal | **Not semantically mappable from current documentation** |

The categorical values are not a source-defined Boolean. The project must not silently equate Full with verified or Partial/Minimal with unverified. The model's defaulting behaviour in the production pipeline is not evidence that a missing source field is true.

## Required evidence before a defensible transfer result

1. Obtain written source documentation or dataset-author confirmation defining the meaning of each KYC category and whether it is equivalent to the model's Boolean feature.
2. Confirm timestamp timezone and whether timestamps are UTC, India Standard Time, or generated without timezone semantics.
3. Freeze the exact external archive by SHA-256 and use only the existing chronological test partition.
4. Load the exact committed model in an isolated environment; record Python, pickle, XGBoost, scikit-learn and SHAP versions. Do not call any training or serialization function.
5. Validate input schema, feature order, missing values, numeric ranges and model class ordering before inference.
6. Save per-row predictions, scores, confusion matrix, ROC-AUC, PR-AUC, threshold results and confidence intervals under this external-validation directory only.
7. Run SHAP only after model inference compatibility is established; validate explainer/model compatibility and retain per-row explanations and aggregate plots.
8. Report the feature-distribution shift and the fact that the external source is synthetic. Do not call this evidence of production Indian-bank generalisation.

## Approved exploratory sensitivity run

The user has approved running both of the following read-only sensitivity analyses without contacting the dataset authors:

1. **Full-KYC-only test subset:** retain only external test rows whose sender customer has `kyc_level=Full`, and set the Boolean model input to 1. This is a conditional subset evaluation, not an all-population transfer score.
2. **All-row proxy sensitivity:** explicitly assume `Full=1`, `Partial=0`, and `Minimal=0`. This is an exploratory proxy only and must never be presented as a source-confirmed semantic mapping.

The script `run_frozen_model_sensitivity.py` loaded the existing frozen model read-only, used the fixed chronological 80/20 test partition, derived transaction count from strictly prior sender events, and wrote `results/frozen_model_kyc_sensitivity.json`. The manually dispatched GitHub Actions run 48003295822 passed both jobs, verified the release archive SHA-256, and uploaded the result artifact. The result is committed on the external-validation branch. It did not retrain or serialize the model, change the original IFCB dataset, or overwrite either frozen pickle. The dataset archive SHA-256 is pinned in the script.

## Reporting decision

Results from these two analyses must be labelled **exploratory sensitivity**, with the KYC assumption and timezone/feature-distribution caveats visible. Do not present them as definitive frozen-model transfer validation or production-bank generalisation. The external-only XGBoost/network experiments remain separate experiments.


## Completed exploratory result (8 December 2026)

The committed JSON records both approved sensitivity slices at the unchanged threshold 0.40:

| Slice | n | Positives | Precision | Recall | F1 | FPR | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full-KYC-only test subset | 15,992 | 541 | 0.5828 | 0.3253 | 0.4176 | 0.00815 | 0.6948 | 0.2720 |
| All-row exploratory proxy | 20,012 | 682 | 0.3129 | 0.3592 | 0.3345 | 0.02783 | 0.6888 | 0.2397 |

These metrics are sensitivity evidence only. The Full-KYC-only slice is conditional; the all-row mapping is not publisher-confirmed. The synthetic source, unspecified timestamp timezone, and different construction of `tx_count_7d` prevent a definitive transfer/generalisation claim. The frozen model and SHAP artifacts remain unchanged.
