# Retrieval evaluation readiness and safety record

Date: 8 December 2026
Status: offline audit only. No live retrieval evaluation was run in this work.

## What is available

- The generator defines 63 questions: 57 in-scope items (20 KYC, 15 PMLA, 16 DPDP and 6 fraud) plus 6 out-of-corpus abstention checks. The question-only generation path and structural contract tests do not read the regulatory corpus. No question has been executed against the live retrieval stack.
- Backend/data/eval/make_questions.py contains temporal KYC anchors plus PMLA/DPDP direct anchors. Its lexical phrase report is diagnostic; it cannot certify legal or semantic correctness.
- Backend/ml/citation_validation.py provides claim-level citation-presence, mapping and lexical-overlap screening. It explicitly disclaims semantic entailment, source authority and legal correctness.
- The legacy Backend/ml/evaluate_citations.py contains only 18 questions and uses rbi_kyc_2023 for its first six KYC expectations. That identifier must be reconciled with the current source corpus before any result is interpreted.
- The legacy evaluator compares Flat RAG with GraphRAG and can invoke configured retrieval services. It is not an offline unit test.

## Safety hardening in this change

- The legacy live evaluator now refuses to run unless COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL=1 is explicitly set.
- Its chatbot import is delayed until evaluation starts, so the safety guard and unit tests do not import or contact retrieval services.
- CI tests verify that the evaluator is blocked by default and records the legacy 18-question / KYC-ID mismatch.
- The API-validation workflow push path filter now includes the entity registry and evaluator safety files, matching pull-request trigger coverage.

## Evaluation status

| Work item | Status | What the status means |
|---|---|---|
| 63-question set (57 in-scope + 6 out-of-corpus) | Structurally tested, not live-run | No answers or scores are claimed |
| 53 golden anchors | Human legal/semantic review outstanding | Automated phrase matching is triage only |
| Claim-level citation screening | Offline utility available | Lexical and citation mapping signals only |
| Legacy 18-question evaluator | Guarded, not executed | Old KYC expected IDs need reconciliation |
| Flat-vs-GraphRAG comparison | Not performed | No Neo4j/ChromaDB/Groq calls made |
| Live corpus freshness / current-version checks | Not verified | Existing indexed corpus not inspected or changed |

## Required before a defensible live evaluation

1. Reconcile each expected document ID against the current source corpus and entity-scoped registry.
2. Freeze a versioned question/anchor file with provenance and adjudication status.
3. Have legal/semantic reviewers adjudicate the 53 golden anchors; automated text matching is not a substitute.
4. Define retrieval settings, model/provider versions, top-k, tie handling, no-answer policy and scoring rules before execution.
5. Run Flat RAG and GraphRAG only in an explicitly approved environment with the authorized corpus and graph available.
6. Save raw outputs, source identifiers, timestamps, configuration and reproducible score calculations.
7. Report failures, abstentions and missing current-source evidence; do not convert exceptions into silent zero scores without separate error accounting.

## Scope exclusions

This record does not authorize or perform Neo4j access, ChromaDB access or mutation, corpus rebuilds, IFCB-10K changes, external-dataset changes, frozen-model/SHAP changes, or legal source re-extraction. No benchmark metric is added to the manuscript from this offline work.

## Offline question-set contract

- `python data/eval/make_questions.py --questions-only --output /tmp/complianceiq-questions.json` generates the question JSON and exits before opening `data/chunks.json`.
- `python -m pytest -q data/eval/test_question_set.py` verifies the 63-question total, category counts, unique IDs, source/anchor fields, disabled fraud items pending corpus indexing, and six enabled out-of-corpus abstention checks.
- This structural validation does not establish that legal anchors are accurate, current, or semantically sufficient. It does not invoke retrieval services.


## Automated anchor audit result — 8 December 2026

The latest completed automated audit generated a machine-readable artifact and reported 71 anchor records across 51 primary questions:

| Heuristic status | Records |
|---|---:|
| Exact-match heuristic pass | 28 |
| Version-ambiguous match | 21 |
| Anchor not found | 13 |
| Version-ambiguous review | 6 |
| Low question-overlap review | 3 |

The workflow completed successfully because the audit is report-only; it does **not** mean the anchors passed. Human semantic/legal validation was explicitly not performed. The KYC corpus uses a generic source label that cannot prove 2016-versus-2025 provenance. The 13 unmatched phrases and all ambiguous/low-overlap records remain unresolved; do not convert heuristic statuses into legal validation or retrieval-quality scores. The audit artifact is retained by GitHub Actions for the run associated with the question-set update.


## Additional offline validation hardening — 10 December 2026

The registry validator now flags duplicate entity-scope entries, duplicate excluded-entity entries, duplicate succession-scope entries, and consolidated update dates earlier than publication. Date-only resolver inputs also normalize Python datetime values to their calendar date. The citation evaluator rejects malformed citation shapes and non-string status fields, and normalizes whitespace/case for current-status labels. Offline regression tests cover these conditions and verify that evaluation errors are displayed separately from successful-response denominators. No live retrieval evaluation or benchmark metric was generated.
