# Entity-scoped regulatory metadata runtime implementation

Status: offline runtime registry and tests added on branch `entity-scoped-registry-runtime-dec08`. Not connected to live Neo4j, ChromaDB, extraction, or chatbot retrieval.

## Implemented

- `Backend/ml/regulation_registry.py` provides a deterministic, side-effect-free resolver.
- Explicit entity classes: commercial banks, SFBs, Payments Banks, LABs, RRBs, AIFIs, UCBs, RCBs and NBFCs.
- Fraud succession is date-aware and entity-scoped. The 2026 commercial-bank direction cannot supersede the 2024 direction for RRBs or AIFIs; those classes have separate 2026 instrument records. Applicability for other institution classes remains unresolved.
- KYC 2025 editions are represented separately for commercial banks, SFBs, Payments Banks, LABs, RRBs, AIFIs, UCBs, RCBs and NBFCs. RBI reference numbers and entity-specific consolidated update dates are recorded where the checked-in source audit provides them; commencement remains unverified rather than inferred.
- Publication date, consolidated update date and commencement are separate. KYC commencement remains unknown where the checked-in source audit did not establish it; the update date is not substituted.
- Six institution-specific money-mule SOP amendments are represented independently, with default provision commencement 1 July 2027 and optional earlier bank adoption only when supplied as verified input.
- Unknown institution types and unknown commencement dates fail closed with review-required states.

## Example

Run from `Backend`:

```python
from ml.regulation_registry import resolve_instruments

result = resolve_instruments(
    "fraud_risk_management", "regional_rural_bank", "2026-08-01"
)
```

## Tests

`Backend/ml/test_regulation_registry.py` covers entity scope, succession boundaries, separate RRB/AIFI successors, KYC edition selection, unknown entities, date handling, SOP commencement, early adoption and defensive copies.

## Deliberate boundaries

- This offline registry does not replace the legacy Neo4j resolver in `chatbot.py`. Connecting it to live retrieval would require live corpus metadata and graph/retrieval integration, which are excluded by the current no-Neo4j/no-ChromaDB boundary.
- No PDF was downloaded, hashed or re-extracted. Reference numbers, file hashes, retrieval timestamps and paragraph-level provenance remain pending rather than fabricated.
- The registry is based on the checked-in RBI source audits; final legal applicability review and source-by-source verification remain necessary before production use.
- It is not an automated account-hold decision engine. The model score must not mechanically trigger a debit hold.
