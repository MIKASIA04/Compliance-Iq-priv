# ComplianceIQ automated anchor audit

This branch adds a schema-aware, **report-only** automated audit for the 51 primary anchors (20 KYC, 15 PMLA, 16 DPDP) and 20 historical KYC comparator strings.

## Run locally

From `Backend/`:

```bash
python data/eval/make_questions.py
python tools/audit_anchors.py
```

The generator writes `data/eval/questions.json`. The audit writes `results/anchor_audit.csv` and `results/anchor_audit.json`.

## Latest automated result

GitHub Actions run [48024127819](https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48024127819) completed successfully and uploaded a machine-readable report with 71 anchor records:

| Automated status | Records |
|---|---:|
| Exact-match heuristic pass | 28 |
| Version-ambiguous KYC match | 21 |
| Anchor phrase not found in indexed chunks | 13 |
| Version-ambiguous KYC review | 6 |
| Low question/anchor lexical overlap review | 3 |

There are 58 normalized exact-phrase matches. These are triage counts, **not accuracy, recall, legal correctness, or citation-entailment scores**. A phrase not found in a chunk does not prove that the law or answer is absent from the source PDF; it means only that the exact normalized anchor phrase was not found in the indexed chunk text.

The updated normalization removes OCR/PDF footnote markers inserted immediately before bracketed text (for example, `1[proceeds`). This improved phrase-presence matching for four records; it does not constitute legal or human correction.

## CI interpretation

The workflow is a report-generation job, not a pass/fail quality gate. A green Actions run means the scripts executed and the report artifact was generated. It does **not** mean all anchors were found or validated. Review the CSV/JSON statuses before making any quality claim.

## Corpus mapping and limitations

The current repository's `data/chunks.json` uses `source`, `section`, and `status`, not `regulation_id`. This audit maps:
- `Pmla 2002` -> PMLA
- `Dpdp 2023` -> DPDP
- `Rbi Kyc Master Direction` -> KYC

The KYC source label is generic and does not distinguish the 2016 and 2025 editions. Therefore KYC phrase presence is reported as version-ambiguous. It cannot establish which edition contains a matching phrase or demonstrate temporal retrieval. The KYC version provenance remains unresolved.

Exact phrase presence and lexical overlap are automated checks only. They do not establish that a passage answers a question, legal sufficiency, current legal applicability, or human semantic validation. The output explicitly records `human_semantic_validation=NOT_PERFORMED`.

See [the detailed triage report](results/ANCHOR_AUDIT_TRIAGE_REPORT.md) for the current not-found records and recommended follow-up checks.

No Neo4j, ChromaDB, Groq, model, IFCB-10K, or frontend resources are changed by this branch.
