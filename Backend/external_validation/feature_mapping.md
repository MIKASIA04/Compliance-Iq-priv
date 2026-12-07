# External dataset feature mapping

## Audit decision

**Frozen-model scoring is blocked pending source clarification of KYC semantics.** The uploaded archive contains `kyc_level` categories `Full`, `Partial`, and `Minimal`; the supplied generation report does not define a binary verified/unverified mapping. Do not assume `Full = True` and `Partial/Minimal = False`.

| Frozen feature | External source | Status | Notes |
|---|---|---|---|
| `amount` | `transactions.amount` | Mapped | Positive numeric INR values; all rows are INR |
| `hour_of_day` | `transactions.timestamp` | Derivable | Timezone unspecified; do not represent as UTC |
| `tx_count_7d` | sender account and timestamp | Derivable | Strictly prior transactions in `[t - 7 days, t)` |
| `kyc_verified` | Sender account -> customer -> `kyc_level` | Blocked | No source definition of binary verification |

## Domain shift

The repository training generator creates `tx_count_7d` independently at random. The external feature is derived chronologically from sender-account history. The semantic name matches, but the generation process differs materially. This must be reported as feature-distribution/domain shift.

## Audited facts

- 100,057 transactions; 3,557 fraud labels (3.555% in generation report)
- All transactions INR; timestamps span 2024-01-01 to 2024-12-31
- Transaction IDs unique; fraud labels agree with scenario labels
- All checked account/customer/merchant/device/IP references resolve
- 63,569 rows have no merchant ID; 43,604 have no receiver account
- Transaction KYC join: Full 79,903; Partial 15,305; Minimal 4,849

## Decision

No frozen-model scoring, threshold tuning, or external ML metrics have been run. Obtain the dataset author's definition of `kyc_level` and timestamp timezone. If a defensible binary mapping cannot be confirmed, choose a separate dataset with an explicit binary KYC field or conduct an alternative analysis without claiming to evaluate the frozen four-feature model.
