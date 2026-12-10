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


## Publisher/institutional metadata spot-check — 11 December 2026

A source-level check was started against publisher/institutional records for the numbered scholarly references. The following entries have direct corroboration in this pass:

| Ref. | Checked fields | Finding |
|---|---|---|
| 1 | Title, author list, journal, volume, pages, DOI | Matches institutional repository and PubMed metadata: *Information Systems*, vol. 54, pp. 209–234 (2015), DOI 10.1016/j.is.2015.02.007. PubMed spells the first author's full name Linh Thao Ly; the manuscript's initials L.T. are consistent. |
| 2 | Title, journal, volume, pages, DOI, year | Matches available bibliographic metadata: *Future Generation Computer Systems*, vol. 159, pp. 161–171 (2024), DOI 10.1016/j.future.2024.05.027. |

Sources for this spot-check:
- Institutional record for ref. 1: https://bia.unibz.it/esploro/outputs/journalArticle/Compliance-monitoring-in-business-processes-Functionalities/991005964844801241
- PubMed record for ref. 1: https://pubmed.ncbi.nlm.nih.gov/26635430/
- Bibliographic record for ref. 2: https://app.cochat.ai/papers/10.1016/j.future.2024.05.027

**Scope limitation:** this pass verifies only refs. 1–2. It does not close the source-by-source audit for refs. 3–32. Ref. 2's cited record is an aggregated bibliographic source rather than the publisher landing page, so the final publisher-level check is still recommended. Keep R2-10/E3 partly open until the remaining entries are checked against publisher or official records.


## Publisher metadata audit — additional verified entries — 11 December 2026

The following bibliography entries were checked against publisher or institutional repository records in addition to refs. 1–2:

| Ref. | Verified metadata | Result |
|---|---|---|
| 3 | Jullum et al.; *Journal of Money Laundering Control*, vol. 23, issue 1, 15 Jan 2020, pp. 173–186; DOI 10.1108/JMLC-07-2019-0055 | Matches publisher-hosted article record. |
| 6 | Cheng, Zou, Xiang and Jiang; *Frontiers of Computer Science*, vol. 19, issue 9, article 199609 (2025); DOI 10.1007/s11704-024-40474-y | Matches journal/publisher page. |
| 9 | Černevičienė and Kabašinskas; *Artificial Intelligence Review*, vol. 57, article 216 (2024); DOI 10.1007/s10462-024-10854-8 | Matches Springer publisher page; institutional repository also reports issue 8 and pages 1–45. Article number 216 is the publisher's canonical locator. |
| 10 | Martins, de Almeida, Cardoso and Nunes; *IEEE Access*, vol. 12, pp. 618–629; DOI 10.1109/ACCESS.2023.3347028; online publication 25 Dec 2023/current version 3 Jan 2024 | Matches IEEE Xplore and ISCTE-IUL institutional repository. The manuscript's 2024 volume citation is appropriate; optionally state online publication date only if needed. |

Sources:
- Ref. 3 publisher record: https://www.sciencedirect.com/org/science/article/pii/S1368520120000643
- Ref. 6 journal page: https://journal.hep.com.cn/fcs/EN/10.1007/s11704-024-40474-y
- Ref. 9 Springer page: https://link.springer.com/article/10.1007/s10462-024-10854-8
- Ref. 9 institutional metadata: https://epubl.ktu.edu/object/elaba%3A205775352/index.html
- Ref. 10 IEEE Xplore: https://ieeexplore.ieee.org/document/10373833/
- Ref. 10 institutional repository: https://repositorio.iscte.pt/entities/publication/b11916b4-1a56-4b31-adba-18c36bb4362d/full

### Tally

Refs. **1, 2, 3, 6, 9 and 10** now have recorded metadata checks (6/32). Ref. 2 still merits a final direct publisher-page check; its record in the first pass was an aggregated bibliographic source. This audit does not close R2-10/E3. References 4–5, 7–8 and 11–32 remain to be individually checked.
