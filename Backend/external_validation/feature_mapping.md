# External dataset feature mapping

## Audit decision

**Frozen-model scoring remains blocked.** The source provides categorical `kyc_level` values `Full`, `Partial`, and `Minimal`, but the supplied archive does not define a binary `kyc_verified` mapping. Do not assume `Full = True` and the other categories = False.

| Frozen model feature | External source | Status | Notes |
|---|---|---|---|
| `amount` | `transactions.amount` | Mapped | All transactions are INR; positive numeric values |
| `hour_of_day` | `transactions.timestamp` | Derivable | Timezone is unspecified; do not label as UTC |
| `tx_count_7d` | `transactions.sender_account`, `timestamp` | Derivable | Count strictly prior sender transactions in `[t - 7 days, t)`; exclude same-timestamp and future rows |
| `kyc_verified` | sender account -> accounts -> customer -> `kyc_level` | Blocked | No source definition of boolean verification |

## Audit findings

- 100,057 transaction rows; 3,557 fraud-labelled rows (3.555%)
- 96,500 normal rows; fraud labels agree with scenario labels in all audited rows
- All transactions use INR; timestamps span 2024-01-01 to 2024-12-31
- Transaction IDs are unique; checked account/customer/merchant/device/IP references resolve
- 63,569 transactions have no merchant ID; 43,604 have no receiver account
- Sender KYC join counts: Full 79,903; Partial 15,305; Minimal 4,849

## Feature-distribution caveat

The repository's training generator creates `tx_count_7d` independently at random. The external value is derived from chronological sender-account history. The feature name matches, but the generation process differs materially. This is a domain/feature-distribution shift and must be disclosed.

## Evaluation decision

No frozen-model scoring, threshold tuning, or cross-dataset model metrics should be reported until the dataset author confirms KYC semantics and timestamp timezone. If binary KYC meaning cannot be confirmed, choose a different external dataset with an explicit binary KYC field or report a separate analysis that does not claim to evaluate the frozen four-feature model.
