# ComplianceIQ automated anchor audit

This branch adds a schema-aware automated audit for the 51 primary anchors (20 KYC, 15 PMLA, 16 DPDP) and the 20 historical KYC comparator strings.

## Run locally

From `Backend/`:

```bash
python data/eval/make_questions.py
python tools/audit_anchors.py
```

The generator writes `data/eval/questions.json`. The audit writes `results/anchor_audit.csv` and `results/anchor_audit.json`.

## Corpus mapping and limitation

The current repository's `data/chunks.json` uses `source`, `section`, and `status`, not `regulation_id`. This audit maps:
- `Pmla 2002` -> PMLA
- `Dpdp 2023` -> DPDP
- `Rbi Kyc Master Direction` -> KYC

The KYC source label is generic and does not distinguish the 2016 and 2025 editions. Therefore KYC phrase presence is reported as version-ambiguous. It cannot establish which edition contains a matching phrase or demonstrate temporal retrieval.

## Interpretation

Exact phrase presence and lexical overlap are automated checks only. They do not establish that a passage answers a question, legal sufficiency, current legal applicability, or human semantic validation. The output explicitly records `human_semantic_validation=NOT_PERFORMED`.

No Neo4j, ChromaDB, Groq, model, IFCB-10K, or frontend resources are changed by this branch.
