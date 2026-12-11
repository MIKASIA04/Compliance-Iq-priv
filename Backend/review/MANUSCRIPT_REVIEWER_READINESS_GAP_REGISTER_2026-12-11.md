# Manuscript readiness and reviewer-response gap register

Date: 11 December 2026
Scope: reviewer revision and research-paper readiness; frontend and full deployment excluded.
Repository state: PR #48, draft and unmerged. This register is an evidence-based planning record, not a publisher acceptance or legal-compliance certification.

## Executive decision

**Not yet submission-ready.** Several reviewer points are addressed or substantially improved, but the paper still lacks independently reproducible retrieval evidence, current-edition corpus provenance, completed answer-level semantic/legal review, and final manuscript artifact/publisher checks. Do not describe every reviewer comment as fully addressed.

## Reviewer-response status

| Reviewer item | Current assessment | Evidence already present | Remaining closure condition |
|---|---|---|---|
| R1a vendor comparison | Addressed with bounded claims | Official vendor-authored materials; paper avoids head-to-head performance or superiority claims | Final source/citation and author copyedit |
| R1b independent external validation | Partly addressed | Mendeley synthetic India-centred dataset; external-only rules/ML experiments; frozen-model KYC sensitivity explicitly labelled exploratory | Keep synthetic/label/proxy caveats visible; no real-bank generalisation claim |
| R1c feature rationale/ablation | Addressed | Four-feature rationale and drop-one ablation described in reviewer ledger | Confirm final manuscript tables match saved outputs |
| R1d integration vs classification benefit | Addressed | Manuscript distinguishes integration from measured classification improvement | Final wording check |
| R1e flat-vs-graph retrieval | Partly addressed | Author-supplied 51-question summary is transparently labelled; not independently reproduced | Recover raw per-question queries, gold passages, outputs, configuration and rerun; separately run the 63-question evaluation if it remains in scope |
| R1f risk-combination formulation | Addressed | Formal equation and algorithm included | Final equation/notation consistency check |
| R1g robustness / dataset shift | Partly addressed | Repeated synthetic draws, category counts and external chronological PSI/KS evidence | Clearly separate within-dataset drift from cross-dataset validation; IFCB-10K comparison remains intentionally excluded |
| R1h regulatory coverage and versioning | Partly addressed; high-risk blocker | Offline source-location/context documentation for 20 Commercial Banks KYC anchors; PMLA/DPDP mappings; 71-row source ledger; current-source capture utility added | Obtain and hash current official source PDF; validate offline corpus and anchors; reconcile amendment applicability; complete answer-level semantic review and qualified human legal/compliance sign-off |
| R1i rules vs violation categories | Addressed | Six implemented rules distinguished from five synthetic violation categories | Final table/text alignment |
| R1j terminology and writing | Partly addressed | Technical editing and terminology corrections | Human copyedit/proofread |
| R2-1 introduction | Addressed | Motivation, contributions and organisation | Final proof |
| R2-2 literature review | Addressed | Expanded review | Final citation check |
| R2-3 comparison/results visuals | Addressed | Comparison figure and results graphics | Check all captions and cross-references |
| R2-4 technical edit/placeholders | Partly addressed | Editorial placeholders removed in the reviewed copy | Final proofreading and confirm latest manuscript version |
| R2-5 limitations before conclusion | Addressed | Limitations positioned before conclusion | Final structure check |
| R2-6 evaluation evidence | Partly addressed | External experiments and author-supplied retrieval summary with caveats | Reproduce retrieval evidence; ensure no unrun metric is presented as measured |
| R2-7 layout/page count | Partly addressed | Prior copy rendered single-column A4 (12/13 pages in separate revisions) | Render the actual final version and check the target publisher's template/page limit |
| R2-8 references/citations | Addressed at consistency level | Bibliography/in-text citation consistency audits | Confirm final manuscript's exact version and style |
| R2-9 figure quality | Addressed at inspected-image level | Embedded figure dimensions inspected | Final rendered PDF inspection |
| R2-10 source metadata | Partly addressed | Bibliography source checks and corrected records documented | Final author/style confirmation and proposition-level legal/source review |

## Editor requirements

| Requirement | Current assessment | Remaining closure condition |
|---|---|---|
| E1 dataset DOI/archive/hash | Addressed | Ensure exact dataset version and SHA remain in final manuscript |
| E2 reproducibility detail | Partly addressed | Reconcile final software versions, scripts, corpus counts and exact run commands |
| E3 source validity | Partly addressed | Bibliographic metadata spot checks are not a complete regulatory proposition/source audit; close remaining source/version checks |
| E4 self-citation | Partly addressed | Final reference audit |
| E5 language quality | Partly addressed | Human proofreading |
| E6 editable equations/tables | Addressed in reviewed copy | Check final artifact |
| E7 layout | Partly addressed | Target-template and page-limit verification |
| E8 similarity / AI report | Not completed | Institution-approved licensed report and author review required |

## Blocking research-evidence gaps

1. **Current KYC source provenance:** the live corpus still contains legacy 2016 KYC chunks under a generic label. The newly added fetcher is not evidence that the official PDF has already been downloaded. Need an actual official PDF, retrieval timestamp, SHA-256, extraction, page/paragraph audit and isolated 2025 corpus.
2. **Retrieval evaluation:** the 51-question Flat-vs-Graph figures remain author-supplied, not independently reproduced. The separate 63-question evaluation has not been run. Do not invent or imply results.
3. **Semantic/legal review:** automated phrase/metadata checks are triage, not legal validation. The 53 gold anchors require answer-level source entailment/applicability checks and qualified human sign-off. The 180 concept-by-entity applicability pairs remain unscored.
4. **External validation claims:** the selected Mendeley source is synthetic. The categorical KYC field has no documented Boolean equivalence; frozen-model transfer metrics remain exploratory sensitivity only. Do not describe these as real-bank or definitive cross-dataset generalisation.
5. **Final manuscript artifact:** the current DOCX/PDF version must be identified, rendered and inspected after all evidence corrections. Previous 12/13-page checks do not certify the latest artifact or a publisher template.
6. **Similarity / AI report:** requires the institution's licensed service; cannot be claimed complete here.

## Safe work sequence

1. Fix CI failures and obtain passing tests on the latest PR head.
2. Run the official RBI PDF fetcher in a network-enabled environment; retain its immutable PDF/text hashes and metadata.
3. Generate the isolated current-edition corpus; run K01–K20 source-location and answer-evidence triage against it. Never mutate live chunks/ChromaDB/Neo4j.
4. Reproduce retrieval evaluations only from available raw queries, gold labels and system outputs. If missing, report the 51-question results as author-supplied and the 63-question test as not run.
5. Update manuscript claims/tables from verified outputs only; preserve negative and inconclusive results.
6. Produce and inspect one final DOCX/PDF pair, reconcile all tables/references/figures, then complete publisher-template and similarity checks.

## Preservation boundaries

No frontend or full deployment work is included in this scope. Do not modify Neo4j, ChromaDB, IFCB-10K, the independent external dataset, frozen model/SHAP artifacts, or the live KYC corpus as part of this reviewer-readiness work. The independent dataset and frozen artifacts remain read-only.

## Follow-on engineering update — offline KYC anchor triage

Added `Backend/data/eval/audit_kyc_2025_offline_anchors.py` with regression tests. Once a real isolated current-edition corpus exists, it will:
- accept only the isolated corpus type, expected Commercial Banks source ID and expected 27-Nov-2026 version;
- assess K01–K20 current anchors against paragraph records;
- report exact phrase presence, lexical candidate coverage, paragraph locator and top candidates;
- explicitly label every result as requiring human context review;
- state that neither retrieval evaluation nor legal/semantic validation was performed.

The utility fails closed on a wrong source ID, wrong version, or non-isolated corpus. It does not read/write live chunks or connect to Neo4j/ChromaDB. Tests have been added to the API CI workflow. The actual audit cannot produce meaningful results until the official source capture is executed and the isolated corpus is generated.

CI correction note: the preceding API workflow failed because the test fixture's SOP date did not match the overly strict regular expression. The regex was corrected; the API workflow subsequently reported success on commit `12fab416dd08449df1af0eed20a8260b5a12e2cd`. The new anchor-triage tests are included in the current head `e5425e1ee46c7c2c39d867225eafa92cf4d46828`; their workflow result is pending at this update.

## Follow-on retrieval-evaluation tooling — 11 December 2026

Added `Backend/data/eval/evaluate_retrieval_runs.py` and regression tests. This offline evaluator consumes an explicit gold passage set and saved raw flat/graph retrieval runs; it does not call Neo4j, ChromaDB, Groq, or any live service. It requires paired flat and graph runs for every gold question on the same frozen corpus snapshot and validates passage provenance fields. It writes per-question metrics and aggregate Recall@k, Precision@k, MRR, nDCG, expected-document/entity accuracy and temporal-eligibility counts.

The evaluator explicitly does not measure answer generation or answer faithfulness. It cannot manufacture missing raw retrieval runs or gold passage labels. The existing 51-question comparison therefore remains author-supplied until the question-level artifacts are recovered and rerun; the separate 63-question question set is not itself a completed evaluation. Regression tests cover paired metrics, snapshot consistency, missing paired runs and provenance validation. Tests have been added to the API CI workflow; the latest run is pending.

CI evidence: on commit `456b717c7cfa25dcb07879bb44c650594036db94`, API request validation, transaction-inference safety, automated regulatory anchor audit, and frontend build validation all completed successfully. The new retrieval evaluator and its test additions are later commits and are not covered by that earlier green result.

No retrieval results are claimed. The evaluator is infrastructure only until a valid gold set and raw run files exist.

## Retrieval evaluator CI correction — 11 December 2026

The first CI execution of the paired retrieval evaluator tests exposed a test assertion mismatch: `document_accuracy_at_k` is an aggregate proportion (1.0), not a Boolean. The evaluator output was correct; the fixture assertion incorrectly used identity comparison with `True`. Updated the test to assert the numeric proportion. The earlier run had 84 passing tests, one skipped test and this one failing assertion. The corrected test is on commit `efc752ce8bbc82241e3213ea315149cd381c098b`; a new CI result has not yet appeared. Do not describe the new evaluator test suite as green until that run completes.

The source provenance inventory in that same failed run still reported `NEEDS_SOURCE_REMEDIATION`: six local PDFs, 140 live chunks, and generic KYC source labels remain ambiguous. The audit is read-only; no live corpus changes were made.

## Implementation-progress clarification and gold-template update — 11 December 2026

The previously repeated 74% overall estimate was too static: it did not visibly credit newly implemented offline evaluation tooling, and it blurred implementation readiness with evidence completion. Going forward, track engineering implementation and manuscript/evidence readiness separately.

New implementation in this continuation:
- Added `prepare_retrieval_gold_template.py`, which generates a 51-row annotation CSV from the frozen question generator, leaves entity/as-of-date/passage IDs/locators blank, and marks every row pending independent source annotation.
- Added structural tests for 51-row generation, blank gold fields and duplicate-ID rejection.
- Added both the generator and test to the API workflow path filters and pytest command.
- Corrected the KYC document-ID mapping from question-set alias `rbi_kyc_2025` to the isolated corpus source ID `rbi_kyc_commercial_banks_2025`, so gold labels can align with the source-capture pipeline.

This is a real implementation advance in evaluation tooling, not completed annotation or an evaluation result. The latest workflow for the template test commit was pending at the time of this note; the subsequent document-ID mapping commit has no workflow result returned yet.

### Revised progress accounting

| Workstream | Estimate | Interpretation |
|---|---:|---|
| Backend/API | 85% | Core safeguards and regression coverage; not production deployment |
| Core ML/rules | 90% | Main logic substantially implemented; independent validation limits remain |
| External validation | 85% | External synthetic experiments present; no real-bank or frozen transfer claim |
| Regulatory metadata | 80% | Offline registry/mappings and scope controls; not wired as a validated live retrieval system |
| Source provenance | 55% | Audits and capture tooling exist; official current PDF/hash and current corpus still missing |
| Research evaluation tooling | 72% | Paired evaluator, anchor triage and gold-template pipeline implemented; gold annotation/raw retrieval runs not complete |
| Manuscript readiness | 60% | Reviewer mapping exists; evidence reconciliation and final artifact checks remain |

The arithmetic mean of these seven planning estimates is approximately **75%**. This replaces the repeated 74% headline. It is an engineering planning estimate, not a claim that 75% of reviewer requirements are satisfied or that the manuscript is 75% submission-ready.

### Why the number does not rise faster

The remaining work is concentrated in evidence-dependent gates rather than missing scaffolding: actual official RBI PDF capture, paragraph-level current-source corpus, independent 51-question gold annotation, saved raw flat/graph retrieval outputs, and final manuscript artifact inspection. Without those inputs, code can be completed and tested but it cannot produce defensible research results. Neo4j/ChromaDB and protected datasets/models remain outside the authorised scope.

## Retrieval evaluator hardening — follow-on engineering

Strengthened `evaluate_retrieval_runs.py` to reject duplicate relevant passage IDs and duplicate retrieved passage IDs, require ISO-8601 date fields, and evaluate both `effective_from` and nullable `effective_to` against each question's as-of date. Added regression tests for duplicate passages, malformed dates and expired passages. The fixtures now explicitly include open-ended `effective_to: null` where appropriate.

This closes an evaluator integrity gap: repeated passages can no longer inflate Recall@k, and superseded/expired passages can be excluded from temporal eligibility. It does not create real benchmark results; actual gold annotations and saved flat/graph runs remain required. The strengthened tests have been included in the existing API CI command. CI for the newest commits is pending/not yet returned.
