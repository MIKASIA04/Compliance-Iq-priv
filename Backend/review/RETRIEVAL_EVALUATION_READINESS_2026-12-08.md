# Retrieval evaluation readiness and safety record

Date: 8 December 2026
Status: offline audit only. No live retrieval evaluation was run in this work.

## What is available

- A 57-question retrieval evaluation set and an evaluator were prepared in prior work. Their existence does not mean they have been executed against the live stack.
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
| 57-question question set | Prepared, not live-run | No answers or scores are claimed |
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