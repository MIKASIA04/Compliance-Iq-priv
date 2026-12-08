# Frozen-model external transfer: feasibility and execution gate

Status: **blocked pending source-semantic confirmation**  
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

## Permitted exploratory alternative

If the dataset publisher cannot clarify KYC semantics, a separate sensitivity analysis may test explicitly labelled proxy mappings (for example, Full=1 versus Partial/Minimal=0) **only if the research supervisor approves the proxy experiment**. Such a run must be named exploratory proxy sensitivity, not frozen-model validation or valid cross-dataset transfer. It must not replace the primary result or hide the mapping assumption.

## Current decision

Do not emit a headline frozen-model transfer score from the current archive. The model artifact remains frozen and unmodified. The external-only XGBoost/network experiments are separate experiments and cannot be used as a substitute.
