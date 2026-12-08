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
| R2-4 | Partly addressed | Technical edit completed; final human proofreading remains. |
| R2-5 | Addressed | Limitations precede conclusion. |
| R2-6 | Partly addressed | External-only results, frozen-model sensitivity and repeated-sampling results included; live retrieval evaluation remains unreported. |
| R2-7 | Addressed | Current review copy renders to 12 A4 pages, single-column. Recheck after any further edits. |
| R2-8 | Addressed | References 1–37 are cited in text. |
| R2-9 | Addressed | Embedded figures inspected; image dimensions range from 1,030 to 3,269 pixels on the longer dimension. |
| R2-10 | Partly addressed | Bibliography expanded to 37 items; final source-by-source DOI/page-range/volume/issue validation remains. |

## Editor requirements

| ID | Status | Evidence / remaining boundary |
|---|---|---|
| E1 | Addressed | Mendeley DOI, released archive URL and SHA-256 included. |
| E2 | Partly addressed | Architecture, feature mapping, thresholds and dependencies described; exact final runtime versions and final live corpus chunk counts need confirmation. |
| E3 | Partly addressed | 37 references included; final metadata validation remains. |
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
- PRs #1–#6 remain draft/unmerged. No merge is implied by these audit documents.
- IFCB-10K and Neo4j were not modified.
