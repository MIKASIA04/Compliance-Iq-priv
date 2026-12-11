# ComplianceIQ reviewer response status
Date: 2026-12-08
Status applies to the current reviewer-revision manuscript, not to a merged software release.

## Reviewer 1

| ID | Status | Evidence / remaining boundary |
|---|---|---|
| R1a | Addressed — bounded descriptive comparison | Added named NICE Actimize, SAS AML and Fenergo comparisons, with public vendor sources and explicit limits: vendor claims are not independent evaluations, there is no common benchmark or head-to-head test, and no superiority claim is made. Current official vendor pages and NICE's AML portfolio material were rechecked on 11 Dec 2026. |
| R1b | Partly addressed | Added the independent Mendeley synthetic banking dataset, external-only benchmark and frozen-model sensitivity. It is still synthetic and not independently adjudicated; this does not remove label circularity. |
| R1c | Addressed | Four-feature rationale and drop-one ablation included. |
| R1d | Addressed | Manuscript explicitly states integration does not establish classification improvement. |
| R1e | Partly addressed — author-reported 51-question comparison supplied | The author supplied a 51-question Flat-vs-Graph retrieval table in PR #46 comment #7590106034: expected family rank-1 43/51 (84.3%) flat vs 45/51 (88.2%) graph; expected current version rank-1 35/51 (68.6%) vs 45/51 (88.2%); current-version gold passage top-5 19/51 (37.3%) in both; superseded passage top-5 27/51 (52.9%) flat vs 0 graph. Superseded-citation and applicable-text-withheld metrics were not run/measured; answer generation and significance were not evaluated. These are author-supplied results, not independently reproduced in this branch. The separate 63-question set (57 in-scope + 6 out-of-corpus) remains structurally tested but not live-run. Human semantic/legal anchor review remains outstanding. |
| R1f | Addressed | Formal risk-combination equation and algorithm included. |
| R1g | Partly addressed | Per-category counts, repeated seeds, fresh synthetic draws and external chronological PSI/KS results are included. No IFCB-10K cross-dataset comparison was made because IFCB-10K was explicitly excluded. |
| R1h | Partly addressed — offline source mapping completed; provenance/evaluation still blocked | Offline registry represents nine entity-specific 2025 KYC candidate editions and all nine entity-specific 2026 fraud directions, with NBFC scope constrained. The KYC audit now documents official RBI source locations/context checks for all 20/20 Commercial Banks anchors; PMLA 15/15 and DPDP 16/16 question provisions have offline source mappings and answer-element/commencement notes. The 20-concept × 9-entity applicability worklist (180 candidate pairs) remains unscored. Adwita's 71-row verification ledger remains committed. The checked-in live corpus still has 69 KYC chunks from the historical 2016 Master Direction (updated 14 Aug 2025) under a generic KYC label, not a separately identifiable 2025 Commercial Banks KYC corpus; current-version retrieval therefore cannot be established. PMLA source/version corrections and DPDP phased commencement are documented. Six fraud records are covered by offline resolver tests; no cross-entity succession edges invented. Remaining: retain official source PDFs and hashes/timestamps; reconcile amendment and legacy circular applicability; resolve edition-specific corpus provenance; execute authorized live retrieval; complete full answer-level semantic review and obtain qualified human legal/compliance sign-off. No Neo4j/ChromaDB changes were made.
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
| R2-6 | Partly addressed | External-only results, frozen-model sensitivity (not independently reproduced from the current branch), repeated-sampling results and external chronological train/test drift included. The author also supplied the 51-question retrieval comparison in PR #46 comment #7590106034; it is reported as author-supplied evidence and has not been independently reproduced here. The separate 63-question evaluation remains unrun. |
| R2-7 | Addressed — layout observed | Current v12/v13 review copy renders to 13 A4 pages, single-column in LibreOffice. Publisher template and page-limit compliance still need confirmation. |
| R2-8 | Addressed | Manuscript v12/v13 contains 32 numbered references; all 32 have in-text numeric citations and the citation scan found no out-of-range numeric citation. See the v12 consistency audit. |
| R2-9 | Addressed | Embedded figures inspected; image dimensions range from 1,030 to 3,269 pixels on the longer dimension. |
| R2-10 | Partly addressed — source audit completed, final style/author confirmation pending | Current manuscript v16 contains 32 references; all 32 have in-text citations. A source record has been checked for each entry in `MANUSCRIPT_V12_BIBLIOGRAPHY_CONSISTENCY_AUDIT_2026-12-11.md`, including direct Elsevier confirmation for ref. 2. Source types are distinguished (publisher, proceedings/arXiv, official government instrument, vendor-authored product page). Remaining boundary: final author/style confirmation and legal-claim review; bibliographic checks do not establish legal correctness. |

## Editor requirements

| ID | Status | Evidence / remaining boundary |
|---|---|---|
| E1 | Addressed | Mendeley DOI, released archive URL and SHA-256 included. |
| E2 | Partly addressed | Architecture, feature mapping, thresholds and dependencies described; exact final runtime versions and final live corpus chunk counts need confirmation. |
| E3 | Partly addressed — source audit completed with qualifications | Source identity/metadata checks are recorded for all 32 current references. Ref. 2 is now confirmed against the Elsevier landing page; refs. 27–29 are vendor-authored sources, refs. 4 and 8 use their primary arXiv/proceedings records, and regulatory instruments are checked against official government records. Final publisher-style and legal proposition checks remain separate. |
| E4 | Partly addressed | No unnecessary author self-citation identified; source validity still needs final verification. |
| E5 | Partly addressed | Technical editing completed; final author proofreading remains. |
| E6 | Addressed | Equations and tables are editable Word content. |
| E7 | Addressed — layout observed | Current v12/v13 review copy is single-column and renders to 13 A4 pages in LibreOffice; publisher-specific template/page-limit compliance remains to be checked. |
| E8 | Not completed | Licensed similarity and AI-text reports are not accessible here; authors must run the institution-approved checker. |

## Important evidence boundaries

- The external-only benchmark is not frozen-model transfer.
- The external chronological PSI/KS analysis measures train/test drift within the Mendeley synthetic dataset only; it is not an IFCB-10K-versus-external comparison.
- The 71-record automated anchor audit is lexical/metadata triage, not human legal validation. The separate 71-row source-verification ledger supplied by Adwita is committed at `Backend/review/R1H_71_ROW_SOURCE_VERIFICATION.csv`; P06 was corrected and its match status deliberately left uncomputed pending rerun.
- The author supplied a 51-question Flat-vs-Graph retrieval comparison in PR #46 comment #7590106034. Its summary is recorded above, but raw per-question outputs/configuration were not attached in that comment and the results have not been independently reproduced in this branch. The separate 63-question retrieval evaluation (57 in-scope plus 6 out-of-corpus) has not been run against live Neo4j/Chroma/Groq for this manuscript revision.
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


## Consolidated repository and evaluation update — 8 December 2026

### PR #46 implementation status

PR #46 now contains the offline entity-scoped regulatory metadata registry, its regression tests, a retrieval-evaluation readiness record, and a safety guard for the legacy live 18-question citation evaluator. The latest GitHub Actions run for head `4c36ccb312b8a04f0a77f826559c0bf891ae2627` completed successfully: backend compilation passed; 16 unittest cases passed; the corrected pytest command reported 27 passed and 1 skipped. This is CI evidence only; it is not a live retrieval evaluation or legal sign-off. PR #46 remains open and unmerged.

The registry remains an offline resolver and is not connected to the chatbot's live retrieval path. KYC 2025 commencement remains unverified where the source audit did not establish it. Reference numbers, source-file hashes, retrieval timestamps and paragraph-level provenance remain outstanding. A final legal/source review is still required.

### Retrieval evaluation audit

The corrected generator count is 63 questions: 20 KYC, 15 PMLA, 16 DPDP, 6 fraud and 6 out-of-corpus abstention checks. Of these, 57 are in-scope and 6 are out-of-corpus. An earlier static count of literal `add()` calls missed the six loop-generated abstention checks. Offline structural tests verify the total and category contract; this does not validate anchor correctness or answer quality. The 53 golden anchors still require human legal/semantic adjudication. The separate legacy evaluator contains 18 questions and still expects `rbi_kyc_2023` for its first six KYC items; it is now blocked unless `COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL=1` is explicitly supplied. No Flat-vs-GraphRAG scores were generated.

### External-validation interpretation guard

The repository contains distinct external-only experiment outputs and a verified prediction-export audit. These must not be blended:

- The verified prediction export records the external-only 18-feature result at threshold 0.50: precision 0.8902, recall 0.3328, F1 0.4845, FPR 0.00145, ROC-AUC 0.8396 and PR-AUC 0.5083 (TN 19,302; FP 28; FN 455; TP 227).
- A separate new reproducible external-only benchmark reports a four-feature baseline and a 19-feature temporal model. Its temporal-19 result is precision 0.9393, recall 0.7038, F1 0.8047, FPR 0.00160, ROC-AUC 0.9812 and PR-AUC 0.8544. It uses a different feature definition and protocol; it is not the historical 18-feature result or a frozen IFCB transfer.
- The frozen-model KYC sensitivity results remain exploratory proxy/subset analyses. They do not resolve the source's missing Boolean KYC semantics or timestamp timezone.

All external data are synthetic. None of these results establishes real-bank generalisation or IFCB-10K cross-dataset transfer. IFCB-10K and its saved artifacts remain excluded from this work.

### Manuscript and bibliography boundary

The current repository tree does not contain the revised manuscript or its 26-entry bibliography as a source file. The earlier 12-page DOCX/PDF review copy is described in prior audit notes but is not available in this repository checkout. Therefore a source-by-source 26-reference DOI/venue/page audit and a final manuscript consistency edit cannot be completed from repository evidence alone. The repository documentation can be kept aligned, but the manuscript file itself must be supplied or made available in the Library before it can be directly edited and audited.

### Remaining non-automatable or excluded work

- Human legal/semantic review of 53 anchors.
- Live retrieval comparison and live corpus freshness verification (excluded while Neo4j/ChromaDB remain off-limits).
- Institution-licensed similarity and AI-text reports.
- Final author proofreading and publisher-template certification.
- Source-author confirmation of KYC semantics/timezone if definitive frozen-model transfer is sought.

No live graph/vector-store operation, IFCB-10K access, frozen model/SHAP modification, external dataset modification, or manuscript benchmark claim was made in this update.


## Question-set count correction — 8 December 2026

A static count of only literal `add("...")` calls undercounted the generated question set because six out-of-corpus questions are created in a loop. The correct total is 63: 20 KYC, 15 PMLA, 16 DPDP, 6 fraud and 6 out-of-corpus abstention checks. The in-scope total is 57. An offline `--questions-only` generation path and structural tests now verify this count without reading the regulatory chunk corpus. This does not validate legal semantics or constitute a live retrieval run.


### Automated anchor audit result — 8 December 2026

The latest completed report-only audit (Actions run 48095270850) generated 71 anchor records across 51 primary questions. Status counts: 28 exact-match heuristic passes, 21 version-ambiguous matches, 13 anchors not found, 6 version-ambiguous reviews and 3 low-question-overlap reviews. The audit also reports 58 exact-match records under its broader exact-match field; this is not the same as the 28 final status classifications. Human semantic/legal validation was NOT PERFORMED. The KYC source label is generic and cannot establish 2016-versus-2025 provenance. Workflow success means the report and artifact were generated, not that anchors passed. Artifact: https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48095270850/artifacts/16184285068.


### Latest registry expansion and CI — 8 December 2026

The offline registry now contains nine institution-specific KYC 2025 entries: Commercial Banks, SFBs, Payments Banks, LABs, RRBs, AIFIs, UCBs, RCBs and NBFCs. RBI reference numbers, consolidated update dates and entity-specific official source URLs are populated where the checked-in source audit supports them; commencement remains unverified and is not inferred from update dates. The registry also contains separate 2026 fraud successor records for commercial banks, RRBs and AIFIs, plus six institution-specific money-mule SOP amendment records. Structural validation now checks HTTPS source provenance, date consistency, entity inclusion/exclusion conflicts and succession-scope containment. The 63-question set contains 57 in-scope questions (20 KYC, 15 PMLA, 16 DPDP and 6 fraud) plus 6 out-of-corpus abstention checks. The latest CI run for commit `4bf23aae0aea74a384a25fdd90a63f9370a5739e` passed backend compilation, 16 unittest cases and 38 pytest tests (1 skipped). The anchor audit completed successfully as a report-generation workflow; its legal/semantic limitations remain unchanged. PR #46 remains open and unmerged; the offline registry is not wired into Neo4j, ChromaDB or chatbot retrieval.


### R1h follow-up — 10 December 2026

- Added `Backend/data/eval/kyc_entity_applicability_matrix.json`: 20 baseline KYC concepts mapped to nine candidate entity-specific 2025 instruments (180 candidate pairs; 0 scored; source paragraph verification and human review explicitly pending).
- Corrected PMLA P04 and P06 anchor wording in `Backend/data/eval/make_questions.py`; the source addendum records why the 2022 private member Bill does not replace operative Section 24.
- Added six 2026 fraud-direction records to the offline registry and updated resolver tests so each non-commercial category resolves only to its own instrument. No new 2024-to-2026 supersession edges were added for entities outside the predecessor instrument's proven scope.
- The first CI attempt exposed three stale test expectations for SFB, Payments Banks and LAB. The tests were updated to cover all six additional entity categories. A fresh CI result for the updated test commit must be checked before claiming green.
- The 71-row audit ledger is retained as an artifact for the R1h evidence package; automated statuses remain separate from source review and human legal/semantic sign-off.


#### CI confirmation — 10 December 2026

The latest PR validation for commit `8a2ee818c2469b860929b5cd838cb6718684906e` completed successfully:

- API request validation: workflow run `48581929038`, job `request-validation`, conclusion `success`.
- Automated regulatory anchor audit: workflow run `48581928902`, job `anchor-audit`, conclusion `success`.

This confirms the repository's configured CI jobs passed for that commit. It does not constitute human legal/semantic validation of the golden anchors or prove full regulatory coverage.


## KYC source verification correction — 10 December 2026

Correction to the earlier R1h wording: the official RBI **Commercial Banks – Know Your Customer Directions, 2025** does exist (RBI/DOR/2025-26/169; dated 28 November 2025; updated 29 December 2025), at https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141. All 20 current KYC anchors in the committed source-verification ledger were located in this official instrument and mapped to paragraph references in the CSV. This verifies the Commercial Banks wording only; paragraph 3 limits the instrument to Commercial Banks and excludes SFBs, Payment Banks and LABs. The repository's 69 indexed KYC chunks still represent the 2016 Master Direction, so retrieval-corpus ingestion remains outstanding. The desk review is not qualified human legal sign-off, and the 180 entity-specific candidate pairs remain unscored for the other institution classes.


## Current RBI KYC source version correction — 10 December 2026

The official RBI Commercial Banks KYC consolidated page is updated as on **27 November 2026**, not 29 December 2025. Its amendment chain includes the 29 Dec 2025 immediate-effect CKYCR amendment, the 18 Sep 2026 immediate-effect certified-copy amendment, and the 27 Nov 2026 Second Amendment on money-mule/highly suspicious accounts, effective 1 Jul 2027 or earlier bank implementation. The 20 KYC ledger mappings are preliminary and have been downgraded pending exact full-text paragraph recheck against the current consolidated text and amendments. Do not describe them as fully verified or legally validated. Official consolidated source: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141. The 69 indexed chunks remain the 2016 KYC direction; current 2025 ingestion is outstanding.


### R1e — KYC current-version scope decision — 10 December 2026

The author-supplied 51-question Flat-vs-Graph table remains reportable only with its stated provenance and limitations. Its "current version" metric is **not evidence that the current Commercial Banks KYC Directions, 2025 were retrieved**, because the checked-in corpus still contains 69 KYC chunks from the superseded 2016 Master Direction. The consolidated Commercial Banks 2025 Directions (updated 27 November 2026) and amendment chain have now been identified, but the 51-question KYC slice has not been reproducibly rerun against that source. State in manuscript Section 5.3 that current-version KYC retrieval was not rerun against the 2025 Commercial Banks Directions and that the existing table is author-supplied, not independently reproduced for that current source. Do not claim a current-KYC retrieval improvement from those figures. No live Neo4j/ChromaDB evaluation was performed.

### R1h — author-confirmed KYC scope and remaining work — 10 December 2026

Adwita confirmed that the 20 current KYC anchors are to be checked only against the Commercial Banks – Know Your Customer Directions, 2025. Paragraph 3 limits that instrument to Commercial Banks and excludes Small Finance Banks, Payment Banks and Local Area Banks. The consolidated official page is updated as on 27 November 2026 and includes amendments dated 29 December 2025, 18 September 2026 and 27 November 2026. The 20 candidate paragraph mappings remain pending exact full-text/context recheck; describe any completed work as **source-text verification by the authors**, never legal sign-off. The 180 concept × nine-entity pairs remain **not scored / future work**. The 2016 KYC chunks remain in the checked-in corpus; the 2025 source has not been ingested or evaluated. See `R1H_SOURCE_VERIFICATION_ADDENDUM_2026-12-10.md` for the official source URLs and precise boundary.


## Manuscript Section 5.3 revision — 10 December 2026

The latest anonymous manuscript source available in the Library was `ComplianceIQ_Implementation_Paper_Anonymous_Dec08_2026_v8.docx`. A revised working copy has been prepared as `ComplianceIQ_Implementation_Paper_Anonymous_Dec10_2026_v9.docx` (13-page A4 render). Section 5.3 now:

- distinguishes the planned 63-question live evaluation (not run) from the author-supplied 51-question comparison;
- reports the supplied 51-question figures with explicit provenance and limits, without treating them as independently reproduced or as current-2025-KYC retrieval results;
- scopes the 20 KYC anchors to Commercial Banks only and identifies the consolidated 2025 Directions (updated 27 November 2026);
- records that the 2016 KYC chunks remain in the corpus, so no current-version KYC retrieval result can be inferred;
- keeps the 180 entity-by-concept pairs not scored / future work;
- uses “source-text verification by the authors”, not legal sign-off; and
- states that no live Neo4j/ChromaDB evaluation was performed.

The DOCX was converted to PDF for layout inspection: 13 A4 pages. This is a working manuscript revision, not a final publisher-template or author-approved submission copy.


### Manuscript v10 correction — 11 December 2026

A further evidence-alignment pass was made after inspecting the actual checked-in `Backend/data/chunks.json` on this branch. It contains 140 chunks in total: 22 DPDP, 49 PMLA and 69 KYC chunks labelled `Rbi Kyc Master Direction`; the KYC text is the 2016 Master Direction. It does **not** contain 2025 Commercial Banks KYC chunks. Manuscript v10 corrects the retrieval-method description so it no longer implies that the 2025 KYC Direction is part of the checked-in retrieval corpus. The 20-anchor discussion now distinguishes 20 candidate paragraph mappings from five targeted official-page text checks (K01, K07, K08, K17, K19); the remaining 15 mappings still need full paragraph and surrounding-context verification. The 180-pair matrix remains not scored / future work.

The updated anonymous manuscript is `ComplianceIQ_Implementation_Paper_Anonymous_Dec10_2026_v10.docx`; a fresh LibreOffice render is 13 A4 pages. This supersedes v9 because it aligns the method description with the actual repository corpus inventory.

### CI confirmation for documentation commit — 10 December 2026

For commit `98f00c11654cee841bbebddd9c18032616291f8f`, both configured PR workflows completed successfully:
- API request validation: run `48617011826`, job `request-validation`, success.
- Automated regulatory anchor audit: run `48616431801`, job `anchor-audit`, success.

This confirms the two configured workflows for that commit only. It does not validate the remaining 15 KYC paragraph mappings or establish retrieval quality.


### R1h primary-source evidence update — 11 December 2026

The 20 Commercial Banks KYC anchor rows now include candidate paragraph mappings and supporting context excerpts from the RBI HTML page view. Definitions and operative controls are separated where needed. This is source-location evidence only; it is not legal/semantic adjudication. The page view retrieved in this pass labels itself updated 29 December 2025. Although later RBI source records identify a consolidated page updated 27 November 2026, the 18 September and 27 November 2026 amendment texts have not yet been fully reconciled against every row. The ledger therefore marks all 20 rows BASE_OFFICIAL_RBI_TEXT_PARAGRAPH_LOCATED; LATEST_AMENDMENT_OVERLAY_RECONCILIATION_PENDING. Do not call this a completed 20/20 current-version verification.

K07 is corrected to C.5(1)(vii) for the Designated Director definition plus paragraph 14(1)–(3) for designation controls. K19 is mapped to paragraph 22(1)–(5), with ultimate responsibility specifically in 22(5). K18 includes the Dec 2025 amendment explanation after paragraph 65(10). The scope remains Commercial Banks only; 180 cross-entity pairs remain not scored / future work. The checked-in corpus remains 2016 KYC and no live retrieval run was performed.


## Consolidated 11 December regulatory audit and provenance tooling

The current KYC/PMLA/DPDP source-review documents and the read-only provenance audit utility have been copied onto this registry branch so the source evidence and offline resolver can be reviewed together:
- `docs/regulatory/COMMERCIAL_BANKS_KYC_2025_20_ANCHOR_VALIDATION_2026-12-11.md`
- `docs/regulatory/KYC_20_QUESTION_SEMANTIC_REVIEW_2026-12-11.md`
- `docs/regulatory/PMLA_DPDP_31_QUESTION_SEMANTIC_REVIEW_2026-12-11.md`
- `Backend/tools/audit_source_provenance.py`
- `Backend/tests/test_source_provenance_audit.py`
- `Backend/README_SOURCE_PROVENANCE_AUDIT.md`

The provenance audit now treats immutable source/document IDs and page/paragraph locators as required chunk metadata. It computes local PDF hashes, checks a source manifest, and fails closed on generic KYC labels, missing locators/IDs, hash mismatches or unregistered regulation IDs. It remains read-only with respect to PDFs/chunks and has no ChromaDB/Neo4j calls.

The prior KYC source-verification addendum and 71-row ledger on the registry branch provide more mature row-level provenance than the standalone 20-anchor note. They must be read together: the 71-row ledger explicitly says current KYC paragraph mappings are candidate/source-text evidence, not human legal sign-off; the 180 entity-question pairs remain not scored. The accessible base source and amendment lineage must be archived before asserting a fully reproducible November 2026 corpus snapshot.

Corrections incorporated in the consolidated docs:
- K07 Designated Director: paragraph 14(1)–(3), not the definition-code locator previously stated.
- P04 PMLA Section 24: preserve the charged-under-Section-3 “shall presume” vs other-person “may presume” distinction under the 2013 substituted text.
- P06 PMLA Section 16(1): include the recorded-reasons, assigned-area/authorisation and place/activity conditions.
- P11 Section 5: include the High Court stay-period exclusion and up-to-30-day period after vacation.
- P13 identity verification: map to Section 11A(1)(a), not Section 12.
- DPDP D09 Consent Manager and D11 Data Protection Officer: distinguish the in-force Section 2 definitions from later commencement of operational duties.

No tests have been executed here. The audit code/tests are committed for local/CI execution; no passing result is claimed. No Neo4j, ChromaDB, live corpus, IFCB-10K, external dataset, frozen model/SHAP artifacts or frontend assets were modified.


## Clean-main consolidation note — 11 December 2026

The clean-main consolidation is proposed in PR #48. The 51-question Flat-versus-Graph comparison is author-supplied and not independently reproduced. The 63-question evaluation remains unrun. The checked-in KYC retrieval chunks remain the 2016 Master Direction; no 2025 current-KYC retrieval result is claimed. The offline entity-scoped registry and 180-pair candidate matrix are not connected to Neo4j or ChromaDB; the 180 pairs remain unscored. The source-provenance audit is inventory-only and must not be described as passing legal/source verification. Human semantic review, complete amendment-overlay reconciliation, authentic PDF/hash binding, reference publisher-page checks, licensed similarity/AI reports, and final author/publisher review remain open. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP, or frontend files were changed in this consolidation.

## Official RBI KYC consolidated-page date correction — 11 December 2026

The live RBI consolidated Master Directions page for RBI/DOR/2025-26/169 is identified as **“Updated as on November 27, 2026”** in the official RBI search-indexed page result. The prior note in this file stating that the page header was “Updated as on December 29, 2025” was incorrect and is superseded. The 29 December 2025 event is an earlier amendment, not the current consolidated-page date. The page text separately records amendment footnotes for 18 September 2026 and 27 November 2026. The 18 September amendment is RBI/2026-27/257 (FPI certified-copy facility); the 27 November Second Amendment is RBI/2026-27/311 (money-mule/highly suspicious-account SOP, effective 1 July 2027 or earlier bank implementation). Describe the consolidated-page date and each amendment date separately. The 20 KYC anchor mapping status remains five targeted text checks plus 15 candidate/context-pending mappings; full amendment-overlay reconciliation and human legal/semantic sign-off remain open.

Official sources:
- RBI consolidated page: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- 18 September 2026 amendment: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0
- 27 November 2026 Second Amendment: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx?Id=13763
- RBI press release listing the 27 November 2026 KYC amendment family: https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64062


## Manuscript v12 audit update — 11 December 2026

The generated anonymous manuscript v12 was inspected directly (DOCX plus LibreOffice PDF render). It contains 32 numbered bibliography entries, not 26; all 32 have at least one in-text numeric citation. The in-text citation scan found no citation numbers outside the 1–32 bibliography range. The rendered PDF is 13 A4 pages. A separate audit note is committed at `Backend/review/MANUSCRIPT_V12_BIBLIOGRAPHY_CONSISTENCY_AUDIT_2026-12-11.md`.

This closes the structural citation-coverage portion of R2-8 for v12. It does **not** close R2-10 or E3: every publisher DOI/URL, author/title, venue, volume, issue, page/article number and regulatory instrument/amendment detail still requires source-by-source verification. R2-7/E7 also remain subject to the actual publisher template and page limit; the 13-page A4 render is a layout observation, not template certification.

The manuscript's 51-question Flat-vs-Graph figures are present as author-supplied results. No raw per-question run or live 63-question evaluation was performed in this audit. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP artifact or frontend asset was accessed or modified.

The older statements above describing a 26-entry, 12-page manuscript refer to an earlier copy and are superseded by this v12 audit. Do not use those older counts for the current manuscript.


## Reviewer response refresh — manuscript v13 — 11 December 2026

### Items advanced in this pass

- **R1a:** named vendor capability comparison is now supported by current public materials for NICE Actimize, SAS AML and Fenergo. The manuscript correctly limits this to descriptive positioning: vendor pages are not independent evaluations and no head-to-head benchmark or superiority claim is made. The three vendor claims in the manuscript are consistent with the cited product materials. This closes the descriptive-comparison request, not a comparative-performance study.
- **R2-8:** v12/v13 has 32 numbered references; all 32 are cited in the manuscript body and the numeric citation scan found no out-of-range citation. Structural citation coverage is closed.
- **R2-7 / E7:** the v12/v13 review copy renders to 13 A4 pages in LibreOffice. This is not publisher-template certification; confirm the target venue's page limit and template before submission.
- **E3 / R2-10:** remain partly open. Structural citation coverage does not verify every author/title/DOI/venue/volume/issue/page/article-number field against publisher or official records.
- **R1e / R2-6:** author-supplied 51-question Flat-vs-Graph results remain included with their provenance. They have not been independently reproduced. The 63-question live evaluation remains unrun.
- **R1h:** automated source/anchor workflows passed, but semantic/legal review and complete amendment-overlay reconciliation remain open. The 180 concept-by-entity pairs remain unscored.
- **E8:** licensed similarity and AI-text reports remain external to this environment.

### Manuscript v13 correction

The reproducibility/artifact paragraphs were updated to identify PR #48 as the current open, draft, unmerged consolidation instead of referring to superseded PR #46 as the active revision. The text records the two successful configured workflows on the current PR #48 head and explicitly limits what those workflows prove. It does not claim live graph evaluation or legal sign-off.

The anonymous v13 manuscript renders to 13 A4 pages. This is a working review copy, not author-approved final submission material. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP artifacts, or frontend files were accessed or modified in this pass.


### Current reviewer-item tally after v13 — 11 December 2026

Across the 28 reviewer/editor checklist items (R1a–R1j, R2-1–R2-10, E1–E8), the refreshed status is **15 addressed, 12 partly addressed, and 1 not completed**. On a strict fully-closed basis, 13/28 (46.4%) remain not fully closed. This is a count of checklist items, not a measure of total project effort. Partly addressed items include work that is technically complete but still needs independent evidence, human review, publisher verification, or a live evaluation. E8 requires an institution-licensed similarity/AI-text service and cannot be closed from this environment.

The latest PR #48 code-bearing commit `f4f22527667c2e6a2e59d23f16585d5e089dc74c` had both configured Actions jobs pass (automated regulatory anchor audit and API request validation). Subsequent PR #48 commits in this pass changed reviewer documentation only; no new workflow run was triggered for the latest docs-only head. Do not state that CI reran on the documentation-only head.


### Manuscript v14 — correction to consolidated RBI KYC date — 11 December 2026

A source check of the current official RBI consolidated page result shows RBI/DOR/2025-26/169 as updated on **27 November 2026**. The prior manuscript v13 wording that called 29 December 2025 the current page-header date was incorrect: 29 December 2025 is an earlier amendment event. Manuscript v14 corrects the current consolidated-page date and retains the separate 18 September and 27 November 2026 amendment references. The v14 DOCX was regenerated from v13 and rendered to PDF; the PDF is a 13-page A4 copy. This correction does not close the 15 pending KYC context checks, amendment-level provision reconciliation, or human semantic/legal review.


### Reference audit progress — 11 December 2026

The source-by-source bibliography check has begun. References 1–2 have been checked against institutional/bibliographic records for title, authors, venue, volume, pages and DOI. Ref. 1 is corroborated by both the University of Bolzano repository and PubMed. Ref. 2 is corroborated by an aggregated bibliographic record, but a final publisher landing-page check remains advisable. See `MANUSCRIPT_V12_BIBLIOGRAPHY_CONSISTENCY_AUDIT_2026-12-11.md`.

Do not mark R2-10/E3 complete on this basis: references 3–32 still require individual source-level verification. The 32/32 citation-coverage result remains a separate structural check.


### Bibliography audit completion — manuscript v16 — 11 December 2026

A source-level audit record has now been added for all 32 numbered references in the current manuscript. References 1–32 have been checked against publisher, official government/regulator, institutional repository, proceedings or vendor primary pages as appropriate. The audit identifies explicit exceptions rather than treating every check as equivalent:
- Ref. 2 still needs direct publisher landing-page confirmation; the current corroboration includes an aggregated bibliographic record.
- Refs. 27–29 are vendor-authored product descriptions and support only bounded qualitative capability descriptions, not independent comparative performance.
- Regulatory Acts/Directions are checked for instrument identity, scope and selected commencement details; this does not validate every legal interpretation or claim in the paper.
- Ref. 16's title was corrected to the full publisher title in v15.
- Ref. 25's corrigendum is clarified in v16 as notification dated 10 December 2025 and Gazette publication dated 11 December 2025.

R2-8 remains closed for citation coverage (32/32 bibliography entries cited). R2-10/E3 can be described as **bibliography source-check completed with explicit exceptions**, but should remain partly addressed until the ref. 2 direct publisher check is complete and the author confirms final formatting/style. This audit is not legal sign-off. The v16 DOCX is the current working copy; it has not yet been rendered to a fresh PDF or approved by the authors/publisher.


### Bibliography audit closure update — v16 — 11 December 2026

The audit now contains source-check records for all 32 references in manuscript v16. Reference 2's prior exception was resolved using the direct Elsevier ScienceDirect landing page and a Bournemouth University repository record. Ref. 16's exact publisher title was corrected in manuscript v15; the DPDP corrigendum notification/publication-date distinction was clarified in v16. The bibliography source audit is therefore complete at the identity/metadata level with source-type qualifications. R2-10 and E3 remain marked partly addressed only because final style conformance, author acceptance, and claim-level legal correctness are not established by a metadata audit. This update does not alter the overall reviewer checklist tally.


### KYC provision-location audit completion — 11 December 2026

The separate Commercial Banks KYC source audit now records targeted official-source text checks for **all 20/20 KYC provision locations**. The final seven checked were K01, K06, K07, K11, K16, K18 and K19; the preceding pass documented K08, K09, K10, K12, K13, K15, K17 and K20, in addition to the five initial targeted checks. K07's definition (Chapter I, paragraph 5(1)(vii)) is distinguished from Chapter X paragraph 14's designation requirements.

This advances source-location verification but does **not** close R1h: full answer-level semantic review, amendment-specific applicability, source-PDF/hash retention, edition-specific corpus provenance, and human legal sign-off remain outstanding. The live KYC corpus still has a generic source label shared by historical 2016 and current 2025 KYC text; no live corpus or retrieval store was changed. The 180 entity-by-concept matrix remains unscored.


### PMLA/DPDP consolidated statutory source audit — 11 December 2026

The technical semantic-review document now records a section-by-section official-source location and answer-element checklist for all 15 PMLA questions and provision mapping/commencement classification for all 16 DPDP questions. This advances offline statutory-source documentation; it does not close R1h or constitute human legal sign-off.

Material corrections/qualifications:
- PMLA P03: distinguish the five-year transaction-record period under section 12(3) from the five-year client identity/account-file period under section 12(4), measured from the end of business relationship/account closure, whichever is later.
- PMLA P04: retain section 24's shall-presume limb for a person charged under section 3 and may-presume limb for any other person.
- PMLA P06: complete section 16(1) threshold and place/activity conditions.
- PMLA P11: use the consolidated current section 5(1) wording: up to 180 days, excluding High Court stay and with up to 30 days after vacation. Historical 90/150-day text must not be substituted without version checking.
- PMLA P13: identity verification is section 11A(1)(a), not section 12.
- PMLA P14: general 3–7 years plus fine, with the specified Part A paragraph 2 exception extending the maximum to 10 years.
- DPDP: definitions and selected institutional provisions commenced 13 November 2025; section 6(9) and section 27(1)(d) commenced 13 November 2026; most substantive duties in sections 3–17 commence 13 May 2027. The Rules have a separate staged commencement schedule and a corrigendum; claim-specific rule text still needs checking.

See `docs/regulatory/PMLA_DPDP_31_QUESTION_SEMANTIC_REVIEW_2026-12-11.md` for the complete 31-row disposition and official source links. No question JSON or gold answer was changed. The 51-question Flat-vs-Graph comparison remains author-supplied; the 63-question live evaluation remains unrun. No Neo4j, ChromaDB, live corpus, IFCB-10K, external dataset, frozen model/SHAP artifact or frontend asset was changed.


### Consolidated reviewer work remaining — execution boundary

The offline work that can be completed without the protected runtime is now documented:
- Bibliography identity/source audit: 32/32 references, with source-type caveats.
- KYC source-location/context mapping: 20/20 Commercial Banks anchors.
- PMLA provision/source mapping: 15/15.
- DPDP provision mapping and commencement classification: 16/16.
- Proposed answer-completeness rubric: `Backend/review/PROPOSED_REGULATORY_GOLD_ANSWER_RUBRIC_V1_2026-12-11.md` (draft only; not wired into the benchmark).

The remaining work is no longer simply “find the section number”. It requires:
1. Author/legal reviewer approval of the proposed gold-answer rubric and all material exceptions.
2. Source artifact preservation: official PDF bytes, retrieval timestamp, SHA-256, page/paragraph locators and amendment provenance.
3. Edition-specific live corpus provenance for 2016 versus 2025 KYC, including a reproducible mapping from document ID to chunk and source file.
4. Authorized execution of the 51-question Flat-vs-Graph reproduction (the raw per-question evidence package is not attached to the repository) and the separate 63-question live evaluation.
5. If live retrieval is unavailable or protected stores remain off-limits, explicitly report those evaluations as blocked/not run; do not infer results from offline tests.
6. Final manuscript v16 PDF render, publisher template/page-limit check, author proofreading and institutional similarity/AI reports.

This ledger intentionally does not close R1h, R1e, R1b, R1g, R2-6, R2-10/E3/E4, R1j/R2-4/E5, E2 or E8 based only on offline documentation.


### Latest-head CI and automated anchor audit — commit 61d3a406 — 11 December 2026

Both configured GitHub Actions workflows completed successfully on the latest head commit `61d3a406f4e0731dbcc76e15cfed7ad9d3dec0d9`:

- API request validation workflow run 48635071739: **success**. Dependency installation, backend compileall and request/schema regression test step all completed successfully. The pytest command includes `data/eval/test_regulatory_gold_rubric.py`, so the new 51-ID rubric structural test is included in this passing job.
- Automated regulatory anchor audit workflow run 48635071824: **success**. Generated 63 questions (57 enabled, 6 out-of-corpus), ran the 71-row anchor audit and uploaded artifact `complianceiq-anchor-audit` (artifact ID 16449879161, SHA-256 `fb5326e2147794a393d5f83fddc6c3955526740dd9517151b26f235afb75209a`).

**Important: green workflow status is not equivalent to anchor validation passing.** The report-only diagnostic logged 21 unmatched phrases: all 20 current KYC anchors lack a separately versioned 2025 source corpus label; one superseded KYC phrase (K08) did not match the historical text. The independent 71-row heuristic audit reported:
- EXACT_MATCH_HEURISTIC_PASS: 29
- VERSION_AMBIGUOUS_MATCH: 21
- ANCHOR_NOT_FOUND: 13
- VERSION_AMBIGUOUS_REVIEW: 6
- LOW_QUESTION_OVERLAP_REVIEW: 2
- exact-match records: 58
- human semantic validation: NOT PERFORMED

Interpretation: the workflow and structural tests pass, but the anchor audit expressly reports unresolved version ambiguity and missing anchors. It must not be represented as 51/51 regulatory anchor correctness. This materially confirms the KYC corpus provenance blocker. No live retrieval store was accessed or changed.


### Corrected KYC audit and RBI page-date reconciliation — 11 December 2026

The 71-row automated audit was corrected so the generic historical `Rbi Kyc Master Direction` label is eligible only for the 2016 comparator and cannot satisfy a 2025 current-edition lookup. On commit `3571777e`, the corrected audit reported 29 heuristic exact-match passes, 20 missing current-version KYC source-corpus records, 14 version-ambiguous matches, 5 version-ambiguous reviews, 1 historical anchor not found, and 2 low-overlap reviews. Human semantic validation remains not performed. The audit workflow completed successfully and uploaded artifact ID `16451097931`; this is a successful execution of the diagnostic, not a semantic pass.

A source-date inconsistency was found in the offline corpus builder: it incorrectly required the base RBI page header to say 27 November 2026. The base consolidated page header is 29 December 2025; later 18 September 2026 and 27 November 2026 instruments must be recorded as separate amendment overlays. The builder's input check and version metadata were corrected in commits `9f543635` and `0375e179`. This does not create or ingest the source PDF/text, and no live corpus was changed.

Remaining for this subtask: retain the official base page/source bytes and SHA-256; preserve amendment PDFs/text and hashes separately; produce an explicit paragraph-level amendment overlay; compare all 20 anchors against the correct base plus relevant overlays; then rerun the offline builder and audit. The source builder is an isolated evaluation utility only.


## Latest provenance audit execution — 11 December 2026

The corrected provenance regression suite and read-only repository inventory both completed on commit `60232c56ded42d59ba07f137466de1b4731ea649`.

- API validation workflow run #175: success. The job ran 16 unittest cases and the pytest suite (63 passed, 1 skipped); it also ran the read-only provenance inventory and uploaded its artifact.
- Regulatory anchor audit workflow run #153: success.
- Provenance report artifact ID: `16450839611`, SHA-256 `f20755e27a48d649abf4923a69a4fab434005bed9db9fe40f4a6ba3f23859399`.

The inventory returned `NEEDS_SOURCE_REMEDIATION`: 140 chunks, 6 local PDFs, 0 source-manifest records, 3 distinct source labels (2 exact-label candidates without hash binding; 1 ambiguous KYC label). The generic historical KYC label applies to 69 chunks (indices 71–139); all 140 chunks lack immutable document/source IDs and page/paragraph locators. This confirms the provenance blocker rather than resolving it. The workflow is green because the diagnostic correctly generated the report; the corpus is not certified. The live corpus and Neo4j/ChromaDB were not modified.

## Isolated page-aware PDF snapshot tooling — 11 December 2026

Added `Backend/tools/extract_verified_pdf_snapshot.py` and `Backend/tests/test_verified_pdf_snapshot.py`.

- Requires a one-record source manifest with official title, authority, instrument type, publication date, entity scope, filename, HTTPS URL and SHA-256.
- Verifies the supplied local PDF hash before extraction; mismatches and incomplete manifest records fail closed.
- Emits page-index and paragraph-index records, per-paragraph text hashes, source identity and an explicit locator-quality label. It does not pretend a page-only extraction is a verified legal paragraph.
- Restricts output to `Backend/data/eval/`; it does not read or write live `data/chunks.json`, and does not connect to ChromaDB or Neo4j.
- Adds focused regression coverage for hash mismatch, missing identity fields, page/paragraph locators and empty extraction.
- Adds the isolated test to the API validation workflow and its path filters.

**Execution boundary:** these files have been committed, but the latest PR workflow run has not yet been returned. The test suite has not been independently executed in this session. No authentic source PDF or reviewed source manifest was available in the inspected repository context, so no RBI/PMLA/DPDP document has been extracted and no source authenticity is claimed. The next step is to populate the manifest only after manual official-source verification, then run the isolated extraction and inspect tables/footnotes and locator quality. This does not replace human legal review.


### Latest PR-head verification — 11 December 2026

The consolidated reviewer branch was checked at head commit `edc5ed782101145a7d72aea9882f1f6a5e16af71` (PR #48). Both configured pull-request workflows completed successfully on this exact SHA:

- API request validation tests: [run 48696385022](https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48696385022) — success.
- Automated regulatory anchor audit: [run 48696384931](https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48696384931) — success.

These are workflow execution results, not legal or semantic sign-off. The anchor-audit workflow is a diagnostic; its successful exit must not be interpreted as all regulatory anchors being correct. No human reviews or inline review threads are recorded on PR #48 at this check. PR #48 remains open, draft, unmerged, and mergeable.

The latest PR description now records these exact run IDs and preserves the distinction between successful automated execution and unresolved source/legal review. The 63-question live evaluation remains unrun. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP artifacts, live corpus, or frontend assets were accessed or modified during this verification.


## Engineering implementation status — 11 December 2026 (repository review estimate)

These percentages are planning estimates based on checked-in implementation and available validation evidence. They are not test-coverage percentages, legal approval rates, or production-readiness certifications.

| Workstream | Estimated completion | Evidence / remaining boundary |
|---|---:|---|
| Backend/API hardening | 85% | Request validation, authorization and regression workflows pass; full deployed-environment smoke testing remains. |
| Core ML and deterministic rules | 90% | Existing pipeline and safety checks are present; live model-artifact/runtime verification remains environment-dependent. |
| Independent external dataset validation | 85% | Dataset audit, reproducible external-only models, rules-only evaluation and frozen-model sensitivity output exist; transfer semantics and source-author clarification remain. |
| Regulatory metadata implementation | 80% | Offline entity registry, matrix and proposed gold rubric are implemented; applicability/answer review remains. |
| Regulatory source provenance | 50% | Six PDFs and six manifest records are present; latest audit found no file-hash mismatches or manifest structural issues, but all 140 live chunks still lack immutable source IDs and page/paragraph locators. |
| Frontend implementation/build | 70% | Frontend production build now passes in CI; authenticated browser/API integration, citation rendering and demo-data cleanup still need runtime checks. |
| End-to-end/deployment validation | 40% | API and frontend build workflows pass separately; deployed service, database, CORS, auth and full user journeys are not yet verified together. |
| Research evaluation | 65% | External experiments and structural rubric tests exist; 63-question live evaluation and reproducible Flat-vs-Graph evidence remain outstanding. |
| Manuscript readiness | 60% | Bibliography/source corrections and reviewer ledger exist; final manuscript artifact, verified results integration, proofreading, publisher-template and similarity checks remain. |

**Overall engineering implementation estimate: 70%.** This is a rounded weighted planning estimate across the above workstreams, not a claim that the project is 70% publication-ready.

### Frontend CI added and passed — 11 December 2026

Added `.github/workflows/frontend-validation.yml` to install the locked npm dependencies and run the production Vite build on pull requests and pushes affecting frontend source/configuration.

- Workflow run: https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48696759785
- Result: **success** — `npm ci` and `npm run build` both completed.
- This validates compilation/bundling only; it does not replace browser-level or deployed API smoke tests.

### Latest provenance inventory clarification — 11 December 2026

The latest read-only inventory (API workflow run 48696604349; artifact 16478948517) found six local PDFs and six structurally valid manifest records, with no manifest issues and no file-hash mismatches. However, the overall result remains `NEEDS_SOURCE_REMEDIATION`: 140/140 live chunks still lack immutable document/source IDs and page/paragraph locators. The manifest records themselves explicitly say local file hashes were computed but official source bytes were not byte-compared. Thus the manifest improves document inventory but does not establish authenticity or repair live chunk provenance.

No Neo4j, ChromaDB, IFCB-10K, independent external dataset, frozen model/SHAP artifact, live corpus or frontend application data was modified by this CI addition or inventory verification.



## Scope-adjusted implementation status — latest PR head, 11 December 2026

This section reports only the workstreams the project owner has kept in scope. **Frontend development and full deployment are excluded from both the remaining-work list and the scope-adjusted estimate.** Neo4j remains owned by Adwita and was not accessed. IFCB-10K, the independent external dataset, and frozen model/SHAP artifacts were not modified.

| In-scope workstream | Estimated completion | Current evidence and remaining work |
|---|---:|---|
| Backend/API hardening | 85% | Latest PR-head compile, request/auth/chatbot regression tests and API validation workflow passed. Full environment-specific integration remains. |
| Core ML and deterministic rules | 90% | Existing model/rule implementation and regression safeguards are present; final artifact/runtime verification remains. |
| Independent external dataset validation | 85% | Dataset audit, rules-only reproduction and a separate reproducible external-only ML benchmark exist. Frozen-model transfer remains blocked by undefined Boolean KYC semantics and unspecified timestamp timezone; do not claim transfer validation. |
| Regulatory metadata and entity scope | 80% | Offline entity registry, 180-pair applicability worklist and 51-item rubric structure exist. The 180 pairs are not scored legal determinations. |
| Regulatory source provenance | 50% | Six local PDFs and six manifest records pass structural/hash consistency checks. All 140 live chunks still lack immutable source IDs and page/paragraph locators; official-source bytes have not been independently compared. |
| Research evaluation | 65% | External experiments and structural evaluation safeguards exist. The 63-question live retrieval evaluation remains unrun; the 51-question Flat-vs-Graph comparison is author-supplied and not independently reproduced here. |
| Manuscript readiness | 60% | Reviewer response, bibliography corrections and source-scope notes exist. Remaining: integrate only verified current results, resolve provenance/evaluation boundaries, final proofreading, publisher template and institutional similarity/AI reports. |

**Scope-adjusted overall estimate: approximately 74%.** This is the simple average of the seven in-scope estimates above, rounded to the nearest whole percent. It is a planning estimate, not a test-coverage score, legal validation rate, or publication-readiness claim.

### Latest-head automated verification — 11 December 2026

PR #48 head: `3f30f5244aac810d135ef3a38b5ce1476f61bd96`.

- API request validation workflow [48696953988](https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48696953988): **success**. Compileall, request/auth/chatbot regression tests, isolated KYC snapshot-builder tests and the read-only source-provenance inventory all completed.
- Automated regulatory anchor audit [48696953938](https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48696953938): **success as a diagnostic execution**. The report contains 71 records (51 primary questions) with status counts: 29 exact-match heuristic passes, 14 version-ambiguous matches, 20 missing source corpus, 5 version-ambiguous reviews, 1 anchor not found and 2 low-question-overlap reviews. Human semantic validation is explicitly **NOT PERFORMED**.
- Latest source-provenance inventory still reports 140/140 live chunks without immutable source IDs and page/paragraph locators. The corpus remains unmodified; no ChromaDB or Neo4j access occurred.

A green workflow means the checks ran successfully. It does not mean all anchors passed, source authenticity was proved, legal meaning was validated, or retrieval performance was established.

### Next in-scope work, in priority order

1. Obtain and retain the exact official RBI Commercial Banks KYC consolidated artifact plus the separate 29 Dec 2025, 18 Sep 2026 and 27 Nov 2026 amendment events; record independent source hashes and edition metadata.
2. Build the 2025/2026 KYC source as an isolated page-aware evaluation corpus. Do not overwrite `data/chunks.json`, ChromaDB, or Neo4j.
3. Re-run the 20 current KYC anchor checks against that explicitly versioned corpus and produce a compact exception queue; keep semantic/legal sign-off separate.
4. Execute the 63-question retrieval evaluation only when the authorized live retrieval environment is available; otherwise keep it marked unrun.
5. Reconcile only verified experiment outputs into the manuscript and close the remaining editorial/reference checks.

The next blocking item is source-artifact capture and isolated corpus construction, not frontend or deployment work.

## Isolated current-RBI source capture tooling — 11 December 2026

Added `Backend/tools/fetch_rbi_kyc_snapshot.py` and offline tests in `Backend/tests/test_fetch_rbi_kyc_snapshot.py`. The utility:
- starts from the official RBI Commercial Banks KYC consolidated page (ID 13141), selects a uniquely matching official PDF link, downloads the PDF, and extracts page-labelled text;
- fails closed unless the extracted text contains the current 27-Nov-2026 consolidation marker, the Second Amendment's debit-hold / highly-suspicious / money-mule terms, and the 1-Jul-2027 commencement date (or equivalent date formatting);
- records retrieval time, final URLs, response metadata, PDF and extracted-text SHA-256 hashes, page count, and isolated paragraph records;
- writes only under `Backend/data/eval/kyc_2025_commercial_banks_offline/`; it does not write the live corpus or access ChromaDB/Neo4j/IFCB-10K/model artifacts.

The API validation workflow now includes the fetcher tests and a pinned `pypdf` test dependency. Unit tests cover unique PDF selection, ambiguous/missing link rejection, required current-edition markers, and date-format handling.

**Execution boundary:** the live RBI download has not yet been executed in this environment because outbound DNS/network access is unavailable. Therefore no official PDF snapshot or byte hash is claimed as captured yet. The utility is code added to the PR; its CI tests and the actual external download remain pending. A green test run will establish the utility's test behavior, not official-source capture or legal validation.

Scope-adjusted completion estimate remains approximately **74%**. The new code improves the source-capture path but does not close source provenance until the official PDF is actually retrieved, hashed, extracted and checked. Current PR #48 remains draft/unmerged. Latest code head at this note: `80a6babf9fa282d2efeec70bf4b1b18fb87e2e12`.
