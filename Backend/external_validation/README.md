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
- **Frozen IFCB-model transfer:** load the existing committed IFCB model without retraining and run inference on the external test records. This remains outstanding. The frozen model expects `amount`, `hour_of_day`, `tx_count_7d`, and Boolean `kyc_verified`. The external source only defines categorical `kyc_level` values and does not define their Boolean semantics. Any Full=1 / Partial-or-Minimal=0 mapping is a proxy and must be explicitly disclosed; it is not an authoritative equivalence. The source timestamp timezone is unspecified, and external `tx_count_7d` is historically derived while the IFCB training generator sampled it independently.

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

The external-only model runners (`run_external_benchmark.py` and `run_network_benchmark.py`) are maintained in the separate external benchmark package referenced by the working paper. They use the same Mendeley ZIP and train only on the external chronological training partition. Record the exact runner version, dependency versions, dataset hash, seed, and output files when reproducing them.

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

1. Reproduce the external-only model and network-feature runs from the exact source package and archive, then preserve logs, hashes, predictions, and figures.
2. Execute the frozen IFCB model inference-only on the external test partition when the exact committed binary can be loaded safely. Do not overwrite it; document the KYC proxy limitation and feature-distribution shift.
3. Run full backend tests and deployment smoke tests in the intended environment.
4. Build and test the frontend; replace or label hard-coded demo dashboard and notification values and fix chatbot citation rendering.
5. Finish paper placeholders only from verified outputs and author confirmations.
6. Neo4j/ChromaDB graph and citation evaluation remains intentionally paused until explicitly resumed.

## Preservation statement

IFCB-10K and its saved model/results are not retrained or altered by the external benchmark. Neo4j is not accessed. No production performance, real-bank generalisation, or independently adjudicated-label claim is made.
