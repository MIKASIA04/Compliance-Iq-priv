# Independent external validation — dataset and protocol

## Dataset

- **Title:** Multi-Dimensional Banking Dataset for Fraud Research
- **Contributor:** Anuj Panda; Mendeley Data, version 1
- **DOI:** [10.17632/wsc4tkgk26.1](https://doi.org/10.17632/wsc4tkgk26.1)
- **Landing page:** https://data.mendeley.com/datasets/wsc4tkgk26/1
- **Published:** 27 November 2026
- **Licence:** CC BY 4.0 (publisher-reported)
- **Provenance:** synthetic India-centred banking ecosystem, not operational bank records or independently adjudicated fraud labels.

The supplied V1 archive passed ZIP integrity checks. The audit recorded 100,057 transactions, 3,557 fraud labels, INR currency, unique transaction IDs, and the related entity tables. The archive SHA-256 is recorded in `results/data_audit.json`; the source ZIP is intentionally not committed.

## Strict isolation rules

1. Keep external source data and derived outputs under `Backend/external_validation/`.
2. Do not read, overwrite, regenerate, rename, or use `Backend/dataset/transactions.csv` for this work.
3. Do not retrain, overwrite, or replace `Backend/ml/model.pkl` or `Backend/ml/shap_explainer.pkl`.
4. Do not access or modify Neo4j or ChromaDB.
5. Do not mix external benchmark results with IFCB-10K results.

## Important distinction between experiments

There are two different questions:

- **Within-dataset external benchmark:** train an external-only model on the chronological training partition and test it on the later external partition. The four-feature baseline and the 18 prior-only network-feature experiment belong here. These results are reproducible external experiments, but they are not transfer of the frozen IFCB model.
- **Frozen IFCB-model transfer:** load the existing committed IFCB model without retraining and run inference on the external test records. This remains outstanding. The frozen model expects `amount`, `hour_of_day`, `tx_count_7d`, and Boolean `kyc_verified`. The external source only defines categorical `kyc_level` values and does not define their Boolean semantics. Any Full=1 / Partial-or-Minimal=0 mapping is a proxy and must be explicitly disclosed; it is not an authoritative equivalence. The source timestamp timezone is unspecified, and external `tx_count_7d` is historically derived while the IFCB training generator sampled it independently. An explicitly authorised exploratory sensitivity run has now been completed and is reported below; it does not remove these semantic limitations.

Never claim the external-only models demonstrate cross-dataset transfer.

## Audited feature mapping

| Feature | External source | Status |
|---|---|---|
| `amount` | `transactions.amount` | Mapped; INR |
| `hour_of_day` | `transactions.timestamp` | Derivable; source timezone unspecified |
| `tx_count_7d` | Prior sender-account events | Derivable from strictly earlier events in [t-7 days,t) |
| `kyc_verified` | Joined customer `kyc_level` | No source-defined Boolean mapping |

Do not infer KYC semantics from category names. If a proxy mapping is used for an external-only model experiment, report it as a proxy and keep it separate from frozen-model transfer claims.

## Reproduction

From `Backend/` with the project dependencies installed:

```bash
python -m unittest external_validation.test_evaluate_rules -v
python -m external_validation.evaluate_rules --archive /path/to/mendeley_dataset_v1.zip
```

The rule evaluator uses the final chronological 20% as the test partition, derives sender velocity using only strictly earlier transactions, excludes KYC rule R004 because the source mapping is undefined, and reports subgroup denominators and Wilson intervals. It does not load model/SHAP artifacts or connect to Neo4j/ChromaDB.

The historical working-paper XGBoost results below came from separate runners (`run_external_benchmark.py` and `run_network_benchmark.py`) that are not included in this repository. They are retained solely as historical context and are **not independently reproducible from this branch**. Do not use them as the current benchmark or claim that the new runner reproduces them.

The repository now contains a distinct, executable external-only ML experiment (`run_reproducible_benchmark.py`) with pinned dependencies, deterministic configuration, archive SHA-256 verification, strictly prior-only feature construction, prediction-level output, and a machine-readable metrics report. Its results are reported in the dedicated section below. The separate rules-only evaluator remains independently reproducible and does not regenerate either set of XGBoost results.

## Existing external-only results (working-paper run)

Chronological split: 80,045 training / 20,012 test transactions; test positives: 682.

| Model / policy | Precision | Recall | F1 | FPR | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Existing rules R001–R006 OR | 0.0694 | 0.4282 | 0.1195 | 0.2024 | — | — |
| External-only XGBoost, four features, threshold 0.50 | 0.2244 | 0.7390 | 0.3443 | 0.0901 | 0.8915 | 0.6741 |
| External-only XGBoost + 18 prior-only network features, threshold 0.50 | 0.5098 | 0.7991 | 0.6225 | 0.0271 | 0.9616 | 0.8183 |
| External-only XGBoost + 18 network features, threshold 0.40 | 0.4079 | 0.8152 | 0.5438 | 0.0417 | 0.9616 | 0.8183 |

At threshold 0.50, network-model recall by fraud scenario was: account takeover 223/225 (99.1%), high velocity 77/113 (68.1%), shared-device mule 100/100 (100%), smurfing 124/148 (83.8%), merchant fraud 0/51 (0%), and circular transfer 21/45 (46.7%). The zero merchant-fraud recall is a material limitation and must remain visible. The network-enhanced model is XGBoost with engineered temporal network features, not a GNN.

These are saved working-paper results from the separate external benchmark package; the evaluator in this repository is a rules-only test harness and does not regenerate those XGBoost metrics.

## Remaining work

1. Optionally recover the original historical runner package if those older working-paper metrics must be independently audited; the new reproducible experiment is already included and has its own output.
2. Review the completed frozen-model KYC sensitivity output and decide whether to request source-author clarification. Definitive transfer validation remains blocked by the undocumented Boolean KYC semantics and unresolved timestamp timezone.
3. Run full backend tests and deployment smoke tests in the intended environment.
4. Build and test the frontend; replace or label hard-coded demo dashboard and notification values and fix chatbot citation rendering.
5. Finish paper placeholders only from verified outputs and author confirmations.
6. Neo4j/ChromaDB graph and citation evaluation remains intentionally paused until explicitly resumed.

## Preservation statement

IFCB-10K and its saved model/results are not retrained or altered by the external benchmark. Neo4j is not accessed. No production performance, real-bank generalisation, or independently adjudicated-label claim is made.

## Reproduced rules-only run (uploaded V1 archive)

The original V1 ZIP was re-opened and independently audited again. Its SHA-256 matched the committed audit (`6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b`), and ZIP integrity passed. The committed evaluator logic was reproduced directly against the archive's `transactions.csv`, using the same thresholds and fields as `Backend/ml/rule_engine.py`, with R004 disabled because the publisher does not define a Boolean KYC mapping.

- Chronological split: 80,045 training-period rows / 20,012 test rows.
- Test interval: 2024-10-17 21:13:52 through 2024-12-31 23:59:59.
- Test labels: 682 positive / 19,330 negative.
- Confusion matrix: TN=19,284, FP=46, FN=485, TP=197.
- Precision: 0.8107 (95% Wilson CI 0.7568–0.8550).
- Recall: 0.2889 (95% Wilson CI 0.2561–0.3240).
- F1: 0.4259.
- False-positive rate: 0.00238 (95% Wilson CI 0.00179–0.00317).

Scenario recall: account takeover 179/225 (79.6%); high velocity 17/113 (15.0%); shared-device mule 1/100 (1.0%); smurfing 0/148; merchant fraud 0/51; circular transfer 0/45. This is materially different from the previous all-six-rule sensitivity result because R004 is deliberately excluded and this run uses a chronological 80/20 test partition. Do not compare the two as if they were the same rule policy.

The reproduced output is stored in `results/rule_only_metrics.json`. This is a rules-only external benchmark, not an IFCB frozen-model transfer experiment and not the external-only XGBoost/network experiment.

## Reproducible external-only ML benchmark (new experiment)

The repository now includes `run_reproducible_benchmark.py`, a standalone runner for a **new** external-only experiment. It does not claim to regenerate the historical working-paper metrics listed above. The runner checks the supplied archive SHA-256 against the audited V1 archive, validates the transaction table, derives all temporal features from strictly earlier events, excludes same-timestamp and future events, and trains two XGBoost models using a fixed chronological 80/20 split and random seed 42.

Run from this directory (install `requirements-experiments.txt` first):

```bash
python run_reproducible_benchmark.py --archive /path/to/mendeley_dataset_v1.zip --output results/reproducible_external_ml_results.json
```

The checked-in output `results/reproducible_external_ml_results.json` was regenerated from a fresh full rerun on 8 December 2026, using the uploaded archive whose SHA-256 is `6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b`. Environment versions used for the verified rerun: NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, XGBoost 3.1.3.

| New external-only model | Precision | Recall | F1 | FPR | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Four-feature baseline | 0.9272 | 0.5601 | 0.6984 | 0.00155 | 0.8927 | 0.6824 |
| 18 prior-only temporal features (8 Dec full rerun) | 0.8779 | 0.3372 | 0.4873 | 0.00166 | 0.8392 | 0.5063 |

Confusion matrices (TN, FP, FN, TP): four-feature baseline = (19,300, 30, 300, 382); 18-feature model = (19,298, 32, 452, 230).

Rerun note (8 December 2026): the four-feature result matched the previously checked-in output exactly; the 18-feature result changed from the prior checked-in JSON. A repeated fit, including with single-threaded XGBoost, reproduced the new result in the same runtime. The checked-in metrics JSON was updated to the new run. A fresh test-partition prediction CSV was exported separately as a local evidence artifact and is not committed to this branch. Cross-runtime reproducibility should still be checked before claiming bit-for-bit reproducibility. These results supersede neither the old saved working-paper numbers nor the separate deterministic-rule evaluation. They are a fresh experiment, with a different explicit feature definition and pinned environment. The four-feature baseline outperforms the 18-feature model on this holdout. In the verified rerun, the 18-feature model's recall is especially low for account takeover (33/225; 14.7%); neither model detects merchant-fraud (0/51) or circular-transfer positives (0/45) at threshold 0.50. The 8 December rerun of the 18-feature model detects 35/100 shared-device-mule positives (35.0%), compared with 1/100 for the baseline. The additional features therefore do **not** demonstrate an improvement and must not be presented as a superior network model.

The 18 features summarize sender, receiver, device, IP, and sender-receiver-pair activity over prior 7- or 30-day windows. Device/IP account-cardinality features count both sender and receiver accounts involved in each historical event; their corresponding unique-sender features count senders only. KYC is excluded because the dataset does not define a valid Boolean mapping. The models are external-only XGBoost models; they are not GNNs and do not test transfer of the frozen IFCB model.

Limitations remain: synthetic labels/data, one chronological holdout, unspecified timestamp timezone, failed/reversed transactions included in observed activity histories, no threshold tuning, and no repeated-seed uncertainty estimates. These results do not establish real-bank performance or production readiness.

## Frozen IFCB-model KYC sensitivity workflow

The frozen-model runner reads the original model artifact only and verifies the external archive SHA-256 before evaluation. The completed GitHub Actions run retrieved the versioned private-repository release asset using the GitHub CLI and verified the pinned SHA-256 before inference. The result was uploaded as the `frozen-model-kyc-sensitivity` Actions artifact and then committed to `results/frozen_model_kyc_sensitivity.json`.

For local/offline execution, supply the audited archive directly:

```bash
python -m external_validation.run_frozen_model_sensitivity --model ml/model.pkl --dataset-zip /path/to/audited-dataset.zip --output external_validation/results/frozen_model_kyc_sensitivity.json
```

The supplied archive must match SHA-256 `6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b`. Both reported slices remain sensitivity analyses: Full-KYC-only and the explicitly exploratory all-row proxy.


## Frozen-model sensitivity results (8 December 2026)

The manually dispatched workflow completed successfully (GitHub Actions run 48003295822). Both the offline validation job and frozen-model sensitivity job passed. The release archive download and SHA-256 verification passed before inference. The exact committed model artifact was loaded read-only (SHA-256 `86f34989a7cb12efec507da9a1363e68644d8b3943787cd2e2b3e9dcfde62891`); it was not retrained or serialized.

The output is committed at `results/frozen_model_kyc_sensitivity.json`.

| Frozen-model sensitivity slice | n | Positives | Precision | Recall | F1 | FPR | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full-KYC-only test subset | 15,992 | 541 | 0.5828 | 0.3253 | 0.4176 | 0.00815 | 0.6948 | 0.2720 |
| All-row exploratory KYC proxy | 20,012 | 682 | 0.3129 | 0.3592 | 0.3345 | 0.02783 | 0.6888 | 0.2397 |

At the existing threshold 0.40, the Full-KYC-only confusion matrix is TN=15,325, FP=126, FN=365, TP=176. The all-row proxy confusion matrix is TN=18,792, FP=538, FN=437, TP=245.

Interpretation: these are exploratory sensitivity results, not definitive transfer validation. The Full-KYC-only result is conditional on the subset and cannot represent population-wide performance. The all-row result assumes Full=1, Partial=0, Minimal=0 without source-authoritative support. The timestamp timezone is unspecified, and the derived prior-only `tx_count_7d` has a different data-generating process from the independently sampled IFCB training feature. The source dataset is synthetic. Do not claim real-bank or production generalisation, and do not tune the deployed threshold from this experiment.

The workflow and result do not modify IFCB-10K, the frozen model or SHAP artifacts, Neo4j, ChromaDB, or frontend files.


## Verified prediction-export audit (8 December 2026)

The separately preserved Library export `external_test_predictions_verified.csv` was independently checked for 20,012 rows, 20,012 unique transaction IDs, 682 positive labels, and chronological ordering. Its SHA-256 is pinned in `verify_prediction_export.py` and recorded in `results/verified_prediction_export_metrics_dec2026.json`.

To recompute the reported metrics from that prediction-level export (from `Backend/`):

```bash
python -m unittest external_validation.test_prediction_export_audit -v
python -m external_validation.verify_prediction_export /path/to/external_test_predictions_verified.csv --output external_validation/results/verified_prediction_export_metrics_dec2026.json
```

The audit rejects a different export hash, malformed/duplicate IDs, unexpected row or positive-label counts, non-chronological rows, invalid probabilities, and predictions inconsistent with the fixed 0.50 threshold. It recomputes confusion matrices, precision, recall, F1, FPR, ROC-AUC, PR-AUC and scenario recall. The audit consumes the prediction export; it does not retrain either model or establish cross-dataset transfer. It does not read IFCB-10K or access Neo4j/ChromaDB.
