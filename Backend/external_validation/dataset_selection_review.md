# External dataset selection review

Review date: 8 December 2026

## Decision

Retain **Multi-Dimensional Banking Dataset for Fraud Research**, Mendeley Data V1 (DOI: 10.17632/wsc4tkgk26.1), as the primary independent external benchmark for the current ComplianceIQ study. It is the strongest *verified fit among the candidates screened in this review* for a multi-entity, temporal, India-centred banking-fraud experiment. This is not a claim that no closer dataset exists anywhere.

The dataset is synthetic, not actual Indian bank transaction records. It provides INR-denominated transactions and linked customers, accounts, devices, IP addresses, merchants, and relationship tables. Those characteristics make it useful for testing temporal/entity-network feature engineering. Its categorical KYC field does not define the Boolean semantics required by the frozen IFCB model.

## Candidate comparison

| Candidate | What the public description establishes | Fit for this study | Decision |
|---|---|---|---|
| Mendeley Multi-Dimensional Banking Dataset V1 | 100,057 synthetic transactions; India-centred context; INR; customer/account/device/IP/merchant entities and mapping tables; six fraud scenarios | Strongest match for multi-entity and temporal/network validation; KYC Boolean mapping remains undefined | Retain as primary external benchmark |
| Kaggle Banking Transactions 2019–2024 (550K) | Listing describes India, 550,000 rows, UPI/NEFT/RTGS/IMPS and an `is_fraud` target; the listing was not independently downloadable/inspectable in this review | Potentially useful for transaction-level scale and Indian rails, but data provenance, synthetic/real status, license details, label construction, entity linkages and KYC semantics were not verified | Do not substitute until archive and documentation are audited |
| UPI Transaction Forensics (250K) | Public repository describes a 250,000-row UPI dataset and transaction/channel/device/region fields with a fraud flag | Potentially relevant to UPI, but no verified evidence in this review of linked account/device histories, source provenance or independently adjudicated labels | Candidate for a separate UPI-specific supplementary experiment only after archive audit |
| UPI Fraud Detection System (20K) | Public repository describes transaction, user, merchant and fraud-label tables, with KYC and other behavioural fields | Schema appears relevant, but it is a smaller project-hosted dataset; provenance and label generation require independent verification | Do not treat as a stronger replacement without audit |
| RBI/Dataful annual banking-fraud statistics | Aggregated annual fraud counts and values by banking-operation category, not individual transaction records | Useful for contextual discussion, not transaction-level model validation | Not a substitute |

## Selection rationale and caveats

1. The Mendeley V1 dataset has the most useful documented entity breadth for the current network-feature experiment: customers, accounts, devices, IPs, merchants, and transaction-level scenario labels.
2. India-centred attributes and INR amounts improve contextual alignment, but do not make synthetic records operational Indian bank data.
3. The dataset's `kyc_level` categories (`Full`, `Partial`, `Minimal`) do not define a source-authorised Boolean `kyc_verified` mapping. Do not use an assumed mapping for frozen-model transfer.
4. The external-only model paper experiment's Full=1 / Partial-or-Minimal=0 treatment is a proxy. Keep that proxy explicit and separate from frozen-model transfer.
5. The 550K Kaggle listing may be worth a future audit, but the public listing alone does not establish that it is real data or that it has the entity history and KYC semantics needed here.
6. None of the candidates reviewed provides verified, publicly inspectable, operational Indian bank transaction records with independently adjudicated fraud labels and the full linked feature set needed for this project.

## Source links screened

- Mendeley V1: https://data.mendeley.com/datasets/wsc4tkgk26/1
- Kaggle Banking Transactions 2019–2024: https://www.kaggle.com/datasets/belbino/indian-banking-transactions-20192024
- UPI Transaction Forensics repository: https://github.com/PRATIK-018/upi-transaction-forensics
- UPI Fraud Detection System repository: https://github.com/iamgokulchowdary/UPI-Fraud-Detection-System
- RBI/Dataful annual banking fraud statistics: https://dataful.in/datasets/19680/

## Reconsideration gate

Reconsider the primary dataset only if a candidate archive and its source documentation can be inspected and it demonstrably improves one or more of: (a) provenance and label independence, (b) India-specific payment/banking context, (c) explicit KYC semantics, (d) transaction-level temporal coverage, or (e) linked account/device/IP/merchant relationships. Do not switch based on row count or a dataset title alone.
