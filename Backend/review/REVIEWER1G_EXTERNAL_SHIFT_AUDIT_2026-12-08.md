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

A numeric feature-distribution comparison (e.g. PSI, KS statistic, Wasserstein distance) and a true IFCB-versus-external feature-shift plot are not included. The user explicitly instructed that IFCB-10K must not be touched. The current external prediction export does not contain raw feature values, and the original external ZIP is not currently present in the working container. The IFCB training feature distribution was not opened or recomputed. Do not manufacture a PSI or label external score histograms as feature-shift evidence.

A permissible next step, if the author later authorises it, is a read-only comparison using a previously exported IFCB feature-summary file (not the source dataset), or a pre-existing model-training audit report. Until then, keep the qualitative limitation and do not claim a quantified shift analysis.

## 5. Manuscript reconciliation

The checked manuscript version had stale 18-feature external-only values:
- old paragraph/table: precision 0.8779, recall 0.3372, F1 0.4873, FPR 0.00166, ROC-AUC 0.8392, PR-AUC 0.5063; confusion matrix TN=19,298, FP=32, FN=452, TP=230.
- verified export/JSON: precision 0.8902, recall 0.3328, F1 0.4845, FPR 0.00145, ROC-AUC 0.8396, PR-AUC 0.5083; confusion matrix TN=19,302, FP=28, FN=455, TP=227.

The stale row matches a different `reproduced_external_test_predictions.csv` export, not the file named `external_test_predictions_verified.csv` and not the JSON marked as verified. The manuscript correction must use the latter pair consistently. A corrected DOCX was generated separately for author review; it does not overwrite the Library source or any GitHub file.

## 6. Status

- External-only metrics and scenario recall: independently recomputed from the verified prediction CSV and matched to the JSON.
- Stale manuscript values: identified and corrected in a separate review copy.
- Qualitative feature-generation shift: documented.
- Numeric feature-distribution distance / true feature-shift plot: not computed because IFCB-10K was explicitly excluded and the external archive/raw feature matrix was unavailable in this working session.
- Frozen IFCB transfer: remains a separate sensitivity experiment with unresolved KYC semantics and timezone limitations; not established by the external-only benchmark.
- No IFCB-10K, model/SHAP, Neo4j, ChromaDB or Groq files/services were modified or accessed by this audit.
