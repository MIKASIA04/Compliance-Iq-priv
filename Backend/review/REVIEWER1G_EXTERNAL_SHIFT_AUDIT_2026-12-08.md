# Reviewer 1g — external benchmark and distribution-shift evidence audit
Audit date: 2026-12-08
Base: external-validation-dataset-dec2026

## 1. Evidence files independently checked

- Source dataset identity: Multi-Dimensional Banking Dataset for Fraud Research, Mendeley Data v1, DOI https://doi.org/10.17632/wsc4tkgk26.1
- Archive SHA-256: `6527383aa49985da8ce3453ad2214d80f3af79fb0fa43c026f201e9a4a4ab33b`
- Dataset audit: 100,057 synthetic transactions, 3,557 fraud-labelled records, INR.
- Chronological split: 80,045 training rows and 20,012 test rows; test positives 682.
- Prediction export: `external_test_predictions_verified.csv` (20,012 rows; unique transaction IDs).
- Metrics file: `reproducible_external_ml_results_verified.json`.
- Recomputed metrics from the prediction export agree with the JSON for both models, including confusion matrices and ranking metrics.

## 2. Verified external-only benchmark

These are models trained and evaluated within the external dataset. They are not frozen IFCB-model transfer results and must not be compared as if they were the same experiment as IFCB-10K.

| Model | Precision | Recall | F1 | FPR | ROC-AUC | PR-AUC | TN | FP | FN | TP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Four-feature external-only baseline | 0.9272 | 0.5601 | 0.6984 | 0.001552 | 0.8927 | 0.6824 | 19,300 | 30 | 300 | 382 |
| 18-feature prior-only temporal/network XGBoost | 0.8902 | 0.3328 | 0.4845 | 0.001449 | 0.8396 | 0.5083 | 19,302 | 28 | 455 | 227 |

At the fixed 0.50 threshold, the four-feature baseline has higher recall, F1, ROC-AUC and PR-AUC. The 18-feature model has two fewer false positives but 155 fewer true positives. Do not claim that the larger temporal/network feature set improves overall detection on this holdout.

### Scenario recall (positive test labels only)

| Scenario | Positives | Four-feature baseline TP / recall | 18-feature model TP / recall |
|---|---:|---:|---:|
| Account takeover | 225 | 209 / 0.9289 | 28 / 0.1244 |
| Circular transfer | 45 | 0 / 0.0000 | 0 / 0.0000 |
| High velocity | 113 | 91 / 0.8053 | 96 / 0.8496 |
| Merchant fraud | 51 | 0 / 0.0000 | 0 / 0.0000 |
| Shared-device mule | 100 | 1 / 0.0100 | 35 / 0.3500 |
| Smurfing | 148 | 81 / 0.5473 | 68 / 0.4595 |

Both models fail to detect merchant-fraud and circular-transfer positives at this threshold. This must remain visible in the discussion.

## 3. Distribution-shift interpretation

A substantive feature-generation mismatch is established by the available experiment specifications:

- IFCB-10K's `tx_count_7d` was sampled independently by its synthetic generator.
- The external benchmark derives sender transaction counts from strictly prior events in the chronological transaction stream, excluding same-timestamp and future events.
- Therefore the same feature name does not imply the same distribution or semantics. The source timestamps also have no documented timezone.
- The external dataset is synthetic; its fraud labels are source-generated, not independently adjudicated operational-bank labels.
- KYC was excluded from the external-only models because the source supplies categorical KYC levels and no publisher-defined Boolean mapping.

This supports a qualitative statement about a covariate-generation mismatch and limitations on transfer. It does not provide a numerical distribution distance.

## 4. What is not calculated and why

A numeric chronological train-versus-test comparison was subsequently completed within the external dataset after recovering the original ZIP from the Library. The archive hash matched the audited hash and ZIP integrity passed. Using training-derived decile bins, numeric-feature PSI was: amount 0.001117; hour_of_day 0.001433; prior sender tx_count_7d 0.000500. Two-sample KS statistics were 0.010966 (p=0.042249), 0.007438 (p=0.336851), and 0.010155 (p=0.073129), respectively. Categorical PSI was transaction_type 0.000444, channel 0.001041 and status 0.000058. The small amount KS p-value should be interpreted with its very small effect statistic and the large sample size. These metrics describe temporal train/test drift within the external synthetic source only. They are not an IFCB-10K-versus-external comparison. The external raw feature matrix is now available, but IFCB-10K remains explicitly excluded; no cross-dataset PSI, KS or Wasserstein calculation is permitted under that boundary.

## 5. Manuscript reconciliation

The checked manuscript version had stale 18-feature external-only values:
- old paragraph/table: precision 0.8779, recall 0.3372, F1 0.4873, FPR 0.00166, ROC-AUC 0.8392, PR-AUC 0.5063; confusion matrix TN=19,298, FP=32, FN=452, TP=230.
- verified export/JSON: precision 0.8902, recall 0.3328, F1 0.4845, FPR 0.00145, ROC-AUC 0.8396, PR-AUC 0.5083; confusion matrix TN=19,302, FP=28, FN=455, TP=227.

The stale row matches a different `reproduced_external_test_predictions.csv` export, not the file named `external_test_predictions_verified.csv` and not the JSON marked as verified. The manuscript correction must use the latter pair consistently. A corrected DOCX was generated separately for author review; it does not overwrite the Library source or any GitHub file.

## 6. Status

- External-only metrics and scenario recall: independently recomputed from the verified prediction CSV and matched to the JSON.
- Stale manuscript values: identified and corrected in a separate review copy.
- Qualitative feature-generation mismatch: documented.
- External chronological train/test feature and categorical drift: calculated; CSVs, JSON and three distribution plots generated.
- IFCB-10K-versus-external feature distance: intentionally not calculated because IFCB-10K is excluded.
- Frozen IFCB transfer: remains a separate sensitivity experiment with unresolved KYC semantics and timezone limitations; not established by the external-only benchmark.
- No IFCB-10K, model/SHAP, Neo4j, ChromaDB or Groq files/services were modified or accessed by this audit.


## 8. CI verification

After adding `test_chronological_shift.py` and wiring it into `.github/workflows/external-validation.yml`, GitHub Actions run 48030072878 completed successfully. The offline-tests job passed, including the newly added PSI unit tests. The workflow-dispatch frozen-model-sensitivity job was skipped because this was a pull-request event; no frozen-model experiment was run by this CI run.


## 7. External chronological drift measurements

| Feature | Train mean | Test mean | PSI (train decile bins) | KS statistic | KS p-value |
|---|---:|---:|---:|---:|---:|
| Amount (INR) | 49,191.20 | 50,638.32 | 0.001117 | 0.010966 | 0.042249 |
| Hour of day | 13.7582 | 13.7605 | 0.001433 | 0.007438 | 0.336851 |
| Prior sender transactions in 7 days | 0.4920 | 0.4634 | 0.000500 | 0.010155 | 0.073129 |

Categorical PSI: transaction_type 0.000444; channel 0.001041; transaction status 0.000058. The split is chronological: training 80,045 rows; test 20,012 rows. The sender count is computed from strictly earlier events only; same-timestamp and future events are excluded.

Artifacts generated separately: `external_chronological_feature_shift.csv`, `external_chronological_categorical_shift.csv`, `external_chronological_shift_summary.json`, and PNG distributions for amount, hour and prior seven-day count. These plots show external-source train/test drift, not cross-dataset transfer.
