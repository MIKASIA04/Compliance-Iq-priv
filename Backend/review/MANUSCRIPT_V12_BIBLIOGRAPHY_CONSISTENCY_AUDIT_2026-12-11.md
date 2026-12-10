# Manuscript v12 consistency and bibliography audit

**Audit date:** 11 December 2026  
**Artifact inspected:** `ComplianceIQ_Implementation_Paper_Anonymous_Dec11_2026_v12.docx` and its LibreOffice PDF render.  
**Scope:** structural bibliography/citation consistency and document layout only. This is not a publisher-source verification of every reference.

## Results

| Check | Result |
|---|---:|
| Numbered bibliography entries | 32 |
| Bibliography entries with an in-text numeric citation | 32/32 |
| In-text numeric citation numbers outside the bibliography range | 0 |
| Entries with a DOI string | 23 |
| Entries with a stable URL but no DOI string | 9 |
| PDF page count | 13 |
| PDF page size | A4 |

References 8 and 12 are proceedings papers with publisher/proceedings URLs rather than DOI strings. Government/regulatory instruments and vendor product pages also appropriately use official URLs rather than DOI identifiers. The presence of a DOI or URL is a structural check only; it does not prove that the DOI resolves to the stated title, or that every venue, volume, issue, page range, article number, instrument number, amendment date and effective date is correct.

## Corrections to stale status notes

Earlier status text in this repository refers to a 26-entry, 12-page manuscript. That description is stale for v12. The inspected v12 copy contains **32 references**, all 32 have at least one numeric in-text citation, and the rendered PDF is **13 A4 pages**. Update reviewer response notes and submission checklists to use these v12 counts.

## Reviewer-comment implications

- **R2-8 (references cited):** structural citation coverage is complete in v12: 32/32 bibliography entries are cited.
- **R2-10 (bibliographic metadata):** remains partly open. A source-by-source publisher/official-record check of every metadata field is still required; this audit does not close it.
- **E3 (reference verification):** remains partly open for the same reason.
- **E7 (layout):** v12 is confirmed as 13 A4 pages. It remains necessary to check the actual target publisher template and its page limit.
- **E5 / R1j / R2-4:** automated checks do not replace final human copyediting and author approval.

## Evidence boundary

The document was read from the generated DOCX and its rendered PDF in the working session. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP artifact, or frontend asset was accessed or changed. No live Flat-vs-Graph evaluation was run. The author-supplied 51-question results remain reported with their provenance and limitations; they were not independently reproduced by this audit.
