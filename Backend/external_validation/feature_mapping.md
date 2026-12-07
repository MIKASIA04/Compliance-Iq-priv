# External dataset feature mapping

## Decision: frozen-model scoring is blocked

The external archive contains categorical `kyc_level` values (`Full`, `Partial`, `Minimal`). It does not provide a source-defined mapping to the frozen model's Boolean `kyc_verified` feature. Do not infer that `Full` means verified and the other values mean unverified.

| Frozen model feature | External source | Mapping status | Caveat |
|---|---|---|---|
| `amount` | `transactions.amount` | Mapped | INR values; validate units and missingness in audit |
| `hour_of_day` | `transactions.timestamp` | Derivable | Source timezone is unspecified |
| `tx_count_7d` | sender account and timestamp | Derivable | Strictly prior sender transactions in [t - 7 days, t); exclude current, same-time and future rows |
| `kyc_verified` | sender account -> account -> customer -> `kyc_level` | Blocked | No documented Boolean semantics |

## Audited dataset facts

- 100,057 transactions; 3,557 fraud labels and 96,500 normal labels.
- Transaction IDs are unique; all transactions are INR.
- Timestamps cover 2024-01-01 through 2024-12-31; timezone is not specified.
- The audited account/customer/merchant/device/IP references resolve.
- Sender KYC join counts: Full 79,903; Partial 15,305; Minimal 4,849.
- Fraud labels agree with scenario labels in the audited records.

## Distribution-shift caveat

The original training generator creates `tx_count_7d` independently at random. The external feature is derived from chronological sender-account history. The feature name is the same, but the data-generating process is different. Treat this as a feature-distribution shift and disclose it.

## Evaluation gate

Do not report frozen-model external metrics, tune the deployed threshold, or claim cross-dataset transfer until the dataset publisher confirms KYC semantics and timestamp timezone. If KYC semantics cannot be confirmed, select a different independent dataset with an explicit Boolean KYC field, or restrict the external evaluation to components whose inputs can be validly mapped.
