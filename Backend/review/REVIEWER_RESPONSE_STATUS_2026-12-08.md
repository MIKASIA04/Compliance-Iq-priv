# ComplianceIQ reviewer response status
Date: 2026-12-08
Status applies to the current reviewer-revision manuscript, not to a merged software release.

## Reviewer 1

| ID | Status | Evidence / remaining boundary |
|---|---|---|
| R1a | Partly addressed | Expanded RegTech/AML literature and qualitative capability comparison. Further source-level comparison of named systems is still useful; no superiority claim. |
| R1b | Partly addressed | Added the independent Mendeley synthetic banking dataset, external-only benchmark and frozen-model sensitivity. It is still synthetic and not independently adjudicated; this does not remove label circularity. |
| R1c | Addressed | Four-feature rationale and drop-one ablation included. |
| R1d | Addressed | Manuscript explicitly states integration does not establish classification improvement. |
| R1e | Open / blocked | 57-question set and evaluator are prepared; automated phrase audit is report-only. Live Chroma/Neo4j/Groq evaluation and human semantic/legal anchor review remain outstanding. |
| R1f | Addressed | Formal risk-combination equation and algorithm included. |
| R1g | Partly addressed | Per-category counts, repeated seeds, fresh synthetic draws and external chronological PSI/KS results are included. No IFCB-10K cross-dataset comparison was made because IFCB-10K was explicitly excluded. |
| R1h | Partly addressed | Official RBI source audit and manuscript scope corrections are documented. Registry remains incomplete for entity-specific directions; Neo4j was not modified. |
| R1i | Addressed | Six implemented rules are distinguished from five synthetic violation categories. |
| R1j | Partly addressed | Terminology and technical prose revised; final human copyedit remains. |

## Reviewer 2

| ID | Status | Evidence / remaining boundary |
|---|---|---|
| R2-1 | Addressed | Introduction includes motivation, contributions and organisation. |
| R2-2 | Addressed | Literature review expanded. |
| R2-3 | Addressed | Qualitative comparison figure and results graphics included. |
| R2-4 | Partly addressed | Technical edit completed; editorial placeholders removed from the revised copy, but final human proofreading remains. |
| R2-5 | Addressed | Limitations precede conclusion. |
| R2-6 | Partly addressed | External-only results, frozen-model sensitivity (not independently reproduced from the current branch), repeated-sampling results and external chronological train/test drift included; live retrieval evaluation remains unreported. |
| R2-7 | Addressed | Revised review copy renders to 12 A4 pages, single-column in LibreOffice; check the publisher template and final authoring environment before submission. |
| R2-8 | Addressed | References 1–26 are present and all 26 are cited in the current 12-page manuscript copy; reference metadata still needs source-by-source validation. |
| R2-9 | Addressed | Embedded figures inspected; image dimensions range from 1,030 to 3,269 pixels on the longer dimension. |
| R2-10 | Partly addressed | Bibliography contains 26 entries; all 26 have in-text citations. Source-by-source DOI/page-range/volume/issue validation remains. |

## Editor requirements

| ID | Status | Evidence / remaining boundary |
|---|---|---|
| E1 | Addressed | Mendeley DOI, released archive URL and SHA-256 included. |
| E2 | Partly addressed | Architecture, feature mapping, thresholds and dependencies described; exact final runtime versions and final live corpus chunk counts need confirmation. |
| E3 | Partly addressed | 26 references included; all are cited in text. Final DOI, venue, volume/issue and page/article-number validation remains. |
| E4 | Partly addressed | No unnecessary author self-citation identified; source validity still needs final verification. |
| E5 | Partly addressed | Technical editing completed; final author proofreading remains. |
| E6 | Addressed | Equations and tables are editable Word content. |
| E7 | Addressed | Current review copy is single-column and 12 pages. |
| E8 | Not completed | Licensed similarity and AI-text reports are not accessible here; authors must run the institution-approved checker. |

## Important evidence boundaries

- The external-only benchmark is not frozen-model transfer.
- The external chronological PSI/KS analysis measures train/test drift within the Mendeley synthetic dataset only; it is not an IFCB-10K-versus-external comparison.
- The 71-record automated anchor audit is lexical/metadata triage, not human legal validation.
- The 57-question retrieval evaluation has not been run against live Neo4j/Chroma/Groq for this manuscript revision.
- Repository update as of 8 December 2026 (post-maintenance): PRs #1, #2, #5 and #15 were closed without merging after review because they were stale, overlapping, or included graph/vector-store build changes outside the authorized scope. PR #30 merged the safe setup and offline citation-screening corrections; PR #31 removed remaining frontend demo credentials and improved chatbot citation display; PR #32 changed the chatbot HTTP route to default to flat retrieval rather than implicitly invoke Neo4j-backed retrieval. PR #33 is a separate open change making the live GraphRAG supersession test explicitly opt-in so ordinary test discovery cannot unexpectedly contact Neo4j/ChromaDB. Earlier merged PRs #3, #4, #6, #7, #9, #10, #11, #13, #14, #17 and #18 remain as described in their historical records. PR #7 contains isolated reviewer-audit documentation; PR #9 adds an offline claim-level lexical citation-screening utility and tests; PR #10 adds an entity-scoped regulatory metadata design specification, not a runtime implementation; PR #11 adds RBI KYC source-audit and 2026 money-mule SOP specification documents, not production workflow code. PR #13 hardens production runtime security configuration; PR #14 adds transaction inference/persistence safeguards; PR #17 hardens API request validation; PR #18 hardens ML-service inference, request/response validation, and health checks. These merges do not imply completion of live retrieval evaluation or human/legal anchor validation.
- IFCB-10K and Neo4j were not modified.


## Reference metadata spot-check

Publisher and institutional records were checked for selected high-risk bibliography entries:
- Ref. 16 (de Martim, JURIX 2025): volume 416, pages 282–287, DOI 10.3233/FAIA251598.
- Ref. 17 (Arner, Barberis and Buckley): Northwestern Journal of International Law & Business, vol. 37, no. 3, pages 371–414; the previous manuscript had 371–413 and was corrected.
- Ref. 1: Information Systems, vol. 54, pages 209–234.
- Ref. 2: Future Generation Computer Systems, vol. 159, pages 161–171.
- Ref. 3: Journal of Money Laundering Control, vol. 23, no. 1, pages 173–186.
- Ref. 5: IEEE Transactions on Knowledge and Data Engineering, vol. 35, no. 12, pages 12444–12457.
- Ref. 6: Frontiers of Computer Science, vol. 19, issue 9, article 199609.
- Ref. 9: Artificial Intelligence Review, vol. 57, article 216.
- Ref. 15: LegalBench, NeurIPS 2023 Datasets and Benchmarks Track, DOI 10.52202/075280-1915.

This is a spot-check, not a complete audit of all regulatory source versions or every bibliographic field. The corrected reference 17 page range is in the separate revised DOCX/PDF.

## Additional manuscript audit — 8 December 2026

A revised manuscript copy was prepared separately from the Library source:
- LibreOffice PDF rendering: 12 A4 pages, single-column.
- Removed unresolved editorial placeholders from the retrieval-evaluation section.
- Table 9 now states that live flat-versus-graph retrieval was not run; it reports zero scored questions and no comparative result rather than invented metrics.
- Corrected the external-only 18-feature model row to the independently checked verified prediction export: precision 0.8902, recall 0.3328, F1 0.4845, FPR 0.00145, ROC-AUC 0.8396, PR-AUC 0.5083; TN=19,302, FP=28, FN=455, TP=227.
- Added external chronological train/test drift statistics (PSI and KS) with an explicit statement that these are not an IFCB-10K cross-dataset comparison.
- Corrected the regulatory-scope wording: the configured 2026 Commercial Banks fraud-direction supersession edge is not a complete entity-specific succession model; RRB/AIFI instruments and separate KYC directions are not represented in the graph.
- Removed destructive corpus-refresh and live graph-evaluation commands from the manuscript's safe reproduction command list. The text warns that existing corpus/graph rebuild commands may delete vector collections or clear a Neo4j database.
- Corrected the phrase “on [20] sampled answers” to avoid a false citation-like bracket.
- Bibliography audit: 26 entries (not 37); all 26 have at least one in-text citation. Reference metadata has not yet been fully source-verified.
- Embedded figures: 5 images; dimensions 2600×1040, 1030×535, 1030×545, 2600×1050 and 1920×690 pixels.

Important limitations still open:
- Frozen-model sensitivity numbers are retained as qualified exploratory results in the manuscript, but the current external-validation branch does not contain the frozen model artifact needed to reproduce them; do not call them independently reproduced in this revision.
- No live Neo4j/Chroma/Groq retrieval run or human semantic/legal anchor validation was performed.
- Similarity and AI-text reports require the institution's licensed service.
- The 12-page copy is a formatting revision, not a publisher-template compliance certification.


## Repository maintenance update — after PR #37

The following maintenance changes are merged into `main`:

- PR #30: safe setup and offline citation-screening corrections.
- PR #31: removed remaining frontend demo credentials and improved chatbot citation display.
- PR #32: changed the chatbot HTTP route to default to flat retrieval rather than implicitly invoke Neo4j-backed retrieval.
- PR #33: made the live GraphRAG supersession test explicitly opt-in, preventing ordinary test discovery from unexpectedly contacting Neo4j/ChromaDB.
- PR #34: refreshed reviewer-status documentation.
- PR #35: corrected GraphRAG citation provenance so citations identify the current-version chunks actually used; fallback citations are explicitly marked when current text is unavailable.
- PR #36: made direct execution of the chatbot script default to flat retrieval; live GraphRAG requires the explicit `COMPLIANCEIQ_ENABLE_LIVE_GRAPHRAG=1` opt-in.
- PR #37: records a dedicated `login_locked` audit event after five failed login attempts and tests that event using isolated in-memory SQLite.

The PR #33–#37 changes were merged after their relevant CI checks passed. The latest main commit at this status refresh is to be recorded in the repository history; this document does not claim deployment or production validation.

### Boundaries that remain

- The 53 golden anchors still require human legal/semantic review. Automated phrase matching is triage only.
- No live Neo4j/ChromaDB/Groq evaluation was performed.
- The API and direct-script defaults reduce accidental graph access; they do not validate the live GraphRAG integration.
- No Neo4j, ChromaDB, IFCB-10K, external dataset source files, frozen model/SHAP artifacts, or persistent research assets were accessed or changed during PR #33–#37.
- The independent banking dataset remains synthetic; the external-only benchmark does not demonstrate frozen IFCB model transfer or real-bank generalization.
- Similarity and AI-text reports still require the institution's licensed service.


## Repository maintenance update — after PR #44 (8 December 2026)

This section supersedes any earlier repository-maintenance paragraph in this document that described PR #33 as open or listed PR #37 as the latest completed change.

The following additional changes are merged into `main`:

- PR #38: refreshed this reviewer-status record through PR #37.
- PR #39: repaired root `.gitignore` conflict markers and consolidated generated-file, secret, local database/vector-store, Node, log and editor exclusions.
- PR #40: constrained ML-service risk-level responses and added fail-closed validation tests.
- PR #41: aligned backend CI path filters so the ML response schema and related safety tests trigger the expected workflows on pull requests and main pushes.
- PR #42: tightened production CORS origin validation, including hostname and port validation.
- PR #43: records audit events for login attempts using unknown account identifiers without persisting the submitted identifier.
- PR #44: enforces cross-field consistency in ML-service responses; inconsistent HIGH/MEDIUM or rule-violation responses that are not flagged fail closed.

PRs #39–#44 are merged. The repository's recent PR history reports these changes as merged; this status note does not claim production deployment or runtime validation against a deployed environment.

### Current safe-work boundary

- The above changes are code/configuration and isolated-test hardening. They do not establish live GraphRAG retrieval quality, legal correctness of regulatory anchors, or real-bank generalization.
- The 53 golden anchors still require human legal/semantic review.
- The 57-question live retrieval evaluation remains unrun; no Neo4j/ChromaDB/Groq evaluation is claimed.
- Entity-specific regulatory metadata remains a specification/source-audit task, not a complete runtime registry implementation.
- The independent banking dataset remains synthetic. External-only benchmark results are not frozen IFCB model transfer.
- IFCB-10K, Neo4j, ChromaDB contents, external dataset source files, frozen model/SHAP artifacts, and persistent research outputs remain outside the authorized work scope.
- Final human proofreading, full bibliography metadata validation, publisher-template verification, and institution-run similarity/AI-text reports remain outstanding.
