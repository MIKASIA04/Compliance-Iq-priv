# Independent external validation — dataset and protocol

## Selected independent dataset

- **Title:** Multi-Dimensional Banking Dataset for Fraud Research
- **Contributor:** Anuj Panda
- **Repository:** Mendeley Data
- **Version:** 1
- **DOI:** [10.17632/wsc4tkgk26.1](https://doi.org/10.17632/wsc4tkgk26.1)
- **Dataset landing page:** https://data.mendeley.com/datasets/wsc4tkgk26/1
- **Published:** 27 November 2026
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **Data type:** Fully synthetic; India-centred banking ecosystem, not records from real Indian banks.
- **Published population counts, fraud counts, typology counts and exact file inventory:** not yet independently verified from the versioned dataset metadata and downloaded archive. Do not quote any counts or schema until the source metadata and files are acquired and audited.
- **Related entity tables and exact feature definitions:** pending verification from the dataset's data dictionary and files.

Do not describe the data as real bank transactions or claim operational representativeness. A previous working note mentioned population and label counts, but these are deliberately excluded from the protocol until checked against the primary source.

## Data isolation and preservation rules

1. Keep the downloaded source files under `Backend/external_validation/data/raw/` (or another explicitly configured external-data directory).
2. Keep derived external-only tables and reports under `Backend/external_validation/data/processed/` and `Backend/external_validation/results/`.
3. Never read, overwrite, regenerate, rename, or use `Backend/dataset/transactions.csv`. That path belongs to the protected internal IFCB-10K workstream.
4. Never retrain, overwrite, or replace `Backend/ml/model.pkl` or `Backend/ml/shap_explainer.pkl`.
5. Do not rebuild, migrate, or alter Neo4j or ChromaDB for this evaluation.
6. Record source version, file names, byte sizes, SHA-256 hashes, row counts, label counts, date ranges, and missingness before preprocessing.
7. Do not commit source data unless its licence, size, and repository policy have been checked. A citation and acquisition manifest are sufficient initially.

## Evaluation objective

Measure how the already-frozen ComplianceIQ transaction screening pipeline transfers to a separate Indian-context synthetic banking dataset. This is **external evaluation only**. Do not fit, fine-tune, recalibrate, or select thresholds using the external test records.

Run the frozen system on the external transaction population and compare, on the same eligible records:

- Deterministic rules only.
- Frozen XGBoost model only.
- Combined deployed decision policy (rules OR model threshold).

Use the actual deployed threshold documented in the implementation (currently 0.40 for the transaction screening policy); verify this against the exact commit being evaluated before execution. Do not silently substitute 0.50 or tune a threshold on the external labels.

Report confusion matrix, precision, recall, F1, false-positive rate, specificity, ROC-AUC and PR-AUC where probability scores are available. Because fraud is a minority class, do not use accuracy as the headline metric. Report the six publisher-defined typologies separately where the source labels permit a reliable mapping. Include confidence intervals (preferably bootstrap intervals) and the number of positive/negative examples for every reported subgroup.

## Feature mapping gate — must pass before model scoring

The existing frozen ComplianceIQ model expects four input features:

| Model feature | Candidate external derivation | Required validation |
|---|---|---|
| `amount` | Transaction amount | Confirm numeric value, currency (INR), units and null handling |
| `hour_of_day` | Hour extracted from transaction timestamp | Confirm timezone and timestamp semantics |
| `tx_count_7d` | Count of prior transactions for the relevant account in the preceding seven days | Define account direction (sender/debiting account), strict time ordering, interval boundaries and exclusion of the current/future transaction |
| `kyc_verified` | KYC status joined from account/customer data | Confirm exact field semantics, join cardinality and missing-value policy |

Do not score records until the data dictionary and raw columns confirm these mappings. In particular:
- Never infer KYC status from unrelated customer attributes.
- Never use future transactions to calculate `tx_count_7d`.
- Never use the dataset's own model-generated fraud scores, labels, post-event outcomes, or other target-derived fields as model inputs.
- If an exact feature cannot be derived, report that limitation and stop the full four-feature comparison rather than imputing a convenient value.

## Preprocessing and leakage controls

- Preserve an immutable copy of the source files.
- Validate unique transaction identifiers, duplicate rows, missing values, timestamp parsing, account joins and label consistency.
- Sort chronologically before deriving rolling activity features.
- For each transaction at time t, derive activity only from records with timestamps strictly earlier than t; use a clearly documented seven-day interval.
- Keep the publisher's fraud label and typology fields out of all model inputs.
- Do not use oversampling, SMOTE, class balancing, feature selection or threshold tuning on the external evaluation population.
- Record excluded rows and reasons. Publish both the original population counts and the scored population counts.
- Treat linked-account, device and IP relationships as potential additional analysis, not as inputs to the four-feature frozen model unless the model architecture explicitly supports them.

## Acquisition and audit commands

From the repository's `Backend/` directory, run:

```bash
python external_validation/acquire_and_audit.py all
```

The utility uses only the Python standard library. The Mendeley Data API documentation specifies OAuth2/OIDC authentication for dataset metadata and archive endpoints. API access requires a registered client; Mendeley currently asks users to contact `data-queries@mendeley.com` with a contact email, name, and brief use case to register one. Do not use legacy Mendeley OAuth clients.

After obtaining an access token through the documented OIDC/OAuth2 flow, set `MENDELEY_ACCESS_TOKEN` in the local environment. The utility applies a 2 GiB download limit, checks archive size and publisher-provided SHA-256 when available, and audits CSV headers, row counts and missing values directly from the ZIP without extracting or altering project data. The token is not written to the manifest.

If API client registration is not practical, download the versioned ZIP manually from the official [dataset landing page](https://data.mendeley.com/datasets/wsc4tkgk26/1), then audit it with:

```bash
python external_validation/acquire_and_audit.py audit --archive /path/to/downloaded_dataset.zip
```

The audit writes only under `Backend/external_validation/results/`. Do not substitute a different dataset or mirror without documenting and approving the source change.

Offline unit tests:

```bash
python -m unittest external_validation.test_acquire_and_audit -v
```

## Required outputs

1. `source_manifest.json` — source identity, version, licence, file names, hashes, sizes and publisher-reported facts.
2. `data_audit.json` — actual dimensions, schema, data types, missingness, duplicates, label counts, date range and join integrity.
3. `feature_mapping.md` — exact source columns, transformations, join logic and limitations.
4. `external_metrics.json` and `external_metrics.csv` — aggregate and typology-level metrics with denominators.
5. `confusion_matrices/` and PR/ROC plots.
6. `reproduction.md` — environment, command, commit SHA, frozen artifact hashes and random seeds for any bootstrap procedure.
7. A paper-ready results table with explicit caveats about synthetic data and domain transfer.

## Current status

The user supplied the version-1 ZIP in the conversation. The archive was inspected directly and its ZIP integrity passed. A SHA-256 manifest and CSV audit are recorded in `results/data_audit.json`; the feature mapping decision is recorded in `feature_mapping.md`. The actual archive is not committed to this repository. Audit findings: 100,057 transactions, 3,557 fraud labels, all INR, unique transaction IDs, no fraud-label/scenario mismatches, and all checked account/customer/merchant/device/IP references resolve. However, the frozen-model feature mapping is **blocked** because the source provides categorical `kyc_level` values (Full/Partial/Minimal) without defining a binary `kyc_verified` mapping. `tx_count_7d` can be derived chronologically but its distribution differs from the original model's randomly generated training feature. Timestamp timezone is also unspecified. Therefore no frozen-model scoring, threshold tuning, or external performance metrics have been produced. The existing internal dataset and frozen artifacts remain out of scope and unchanged.
