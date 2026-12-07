# External dataset feature mapping

## Audit decision

**Frozen-model scoring is blocked pending source clarification of KYC semantics.** The uploaded archive contains `kyc_level` categories `Full`, `Partial`, and `Minimal`; the supplied `generation_report.json` does not define a binary verified/unverified mapping. Do not assume `Full = True` and the other categories = False.

| Frozen feature | External source | Status | Notes |
|---|---|---|---|
| `amount` | `transactions.amount` | Mapped | Positive numeric INR values; all 100,057 rows use INR |
| `hour_of_day` | `transactions.timestamp` | Derivable | Parse hour; timezone not specified, so do not represent as UTC |
| `tx_count_7d` | `transactions.sender_account`, `timestamp` | Derivable | Count strictly prior sender-account transactions in `[t - 7 days, t)`; exclude current and future transactions |
| `kyc_verified` | `accounts.customer_id` joined to `customers.kyc_level` | Blocked | Categories are `Full`, `Partial`, `Minimal`; no source definition of boolean verification |

## Important distribution-shift caveat

The repository's training generator creates `tx_count_7d` as a random value for each synthetic transaction; it is not calculated from an account's historical transactions. The external feature is a genuine chronological sender-account count. Although the semantic feature name matches, its generation process differs materially. Report this as a domain/feature-distribution limitation and inspect distributions before interpreting performance.

## Dataset audit highlights

- 100,057 transactions; 3,557 positive labels (3.555% as reported in generation report)
- 96,500 normal rows; scenario labels align with fraud labels in all audited rows
- All transactions are INR; timestamps span 2024-01-01 through 2024-12-31
- Transaction IDs unique; account/customer/device/IP/merchant references checked all resolve
- 63,569 rows have no `merchant_id`; 43,604 rows have no `receiver_account`; do not treat these as generic corrupt rows without considering transaction type
- KYC join distribution by transaction: Full 79,903; Partial 15,305; Minimal 4,849

## Decision

No frozen-model scoring, threshold tuning, or external performance metrics have been run. Request the dataset author's definition of `kyc_level` and timestamp timezone. If the author cannot confirm a defensible binary mapping, use a clearly labelled alternative analysis that does not pretend to evaluate the frozen four-feature model, or select a different external dataset with an explicit binary KYC field.
