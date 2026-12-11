# Bibliography source audit — manuscript v14

**Date:** 11 December 2026  
**Scope:** Source-level spot audit of manuscript references 1–32. This is not a complete publisher metadata audit.

## Verified against publisher or official records

| Ref. | Fields checked | Result |
|---|---|---|
| 1 | Title, authors, journal, volume, pages, DOI | Matches Elsevier/ScienceDirect and PubMed records. |
| 2 | Title, venue, volume, pages, DOI | Matches Elsevier record; FGCS vol. 159, Oct 2024, pp. 161–171. |
| 3 | Title, authors, journal, volume/issue, pages, DOI | Matches Emerald-linked bibliographic record; JMLC 23(1), 173–186 (2020). |
| 5 | Title, journal, volume/issue, pages, DOI | Not independently confirmed in this pass. |
| 6 | Title, authors, journal, year, issue/article number, DOI | Matches publisher record; Frontiers of Computer Science 19(9), 199609 (2025). |
| 7 | Title, authors, conference, pages, DOI | Matches proceedings metadata; KDD 2016, pp. 1135–1144. |
| 9 | Title, authors, journal, volume/issue/article number, DOI | Not independently confirmed in this pass. |
| 10 | Title, authors, journal, volume, pages, DOI | Matches IEEE Xplore / institutional publisher copy; IEEE Access 12, 618–629 (2024). |
| 11 | Title, journal, volume/issue, pages, DOI | Not independently confirmed in this pass. |
| 13 | Title, authors, journal, volume/article number, DOI | Matches Springer Nature record; J Big Data 10, 127 (2023). |
| 14 | Title, authors, venue, pages, DOI | Matches ACL Anthology; ACL 2022, pp. 4310–4330. |
| 15 | Title, track, volume, pages, DOI | Matches NeurIPS 2023 Datasets and Benchmarks record; vol. 36, pp. 44123–44279. |
| 16 | Title, author, proceedings series/volume, first page, DOI | Matches IOS Press/SAGE proceedings record; author is Hudson de Martim; paper begins p. 282; DOI 10.3233/FAIA251598. The six-page range 282–287 is consistent with the proceedings PDF. |
| 17 | Journal, volume/issue, pages, year | Previously spot-checked: Northwestern Journal of International Law & Business 37(3), 371–414 (2017). |
| 18 | RBI instrument identity and repeal context | The 2016 RBI KYC Master Direction is a historical comparator; the 2025 Commercial Banks Direction replaced it. Keep its status explicitly historical/repealed. |
| 19 | RBI instrument number, issue date, consolidated-page date and amendment chain | Official RBI page and amendments confirm RBI/DOR/2025-26/169, issued 28 Nov 2025, current consolidated page updated 27 Nov 2026; 18 Sep 2026 and 27 Nov 2026 amendments are separate instruments. |
| 20 | Act identity and Act number | Not independently checked against India Code in this pass. |
| 21–22 | RBI digital lending circular/direction identifiers and supersession | Not independently checked in this pass. |
| 23 | RBI fraud-risk direction identifier/title/date | Not independently checked in this pass. |
| 24 | DPDP Act identity and Act number | Not independently checked against India Code in this pass. |
| 25 | DPDP Rules G.S.R. 846(E) and corrigendum G.S.R. 892(E) | Gazette/MeitY listing confirms the Rules and corrigendum. The corrigendum is dated 10 Dec 2025; Gazette publication appears 11 Dec 2025. Preserve both dates accurately if describing issue versus publication. |
| 26 | RBI Commercial Banks Fraud Risk Management Directions 2026 | Not independently checked in this pass. |
| 27–29 | Vendor product claims | Official vendor pages were checked for descriptive capability statements. These are vendor-authored claims, not independent evidence of comparative performance. |
| 30 | DPDP Act commencement notification G.S.R. 843(E) | Gazette source was not opened and checked line-by-line in this pass. |
| 31 | RBI KYC Second Amendment 2026 | Official RBI circular confirms RBI/2026-27/311 dated 27 Nov 2026; SOP effective 1 July 2027 or earlier date chosen by a bank. |
| 32 | RBI KYC Amendment 2026 | Official RBI notification confirms RBI/2026-27/257 dated 18 Sep 2026; immediate commencement and FPI certified-copy amendment. |

## Confirmed source corrections / cautions

1. **Reference 19:** Use “updated as on 27 November 2026” for the current consolidated RBI page. Do not use 29 December 2025 as its current header date; that is an earlier amendment event.
2. **References 31–32:** Keep the two amendment records distinct. The September 2026 certified-copy amendment came into force immediately. The November 2026 money-mule/highly-suspicious-account SOP is not universally effective until 1 July 2027, unless a bank adopts it earlier.
3. **Reference 25:** Distinguish the corrigendum's date (10 December 2025) from its Gazette publication date (11 December 2025) where relevant.
4. **Reference 16:** The proceedings paper is by Hudson de Martim. Its proceedings series is *Frontiers in Artificial Intelligence and Applications*, volume 416; first page 282; DOI 10.3233/FAIA251598. Do not shorten the author to “de Martim, H.” if the target style expects surname capitalization consistently; apply one style uniformly.
5. **Reference 15:** The NeurIPS Datasets and Benchmarks track record confirms the DOI and page range. The full author list is long; use the target publisher's permitted et-al convention consistently.

## Remaining work before R2-10 / E3 can be closed

- Complete authoritative publisher/Crossref/official-source verification for every remaining reference field, especially refs. 4, 5, 8, 9, 11, 12, 18, 20–26 and 30.
- Open and verify each official legal instrument, including amendment and commencement status, rather than relying only on a citation landing page.
- Verify all 32 bibliography entries against the exact final manuscript export after any subsequent edits.
- Confirm target venue citation style and whether long author lists should be truncated.

## Evidence boundary

This audit confirms a subset of bibliographic records and identifies remaining source checks. It does **not** close R2-10 or E3. It does not provide legal advice, human semantic validation, or live retrieval evaluation. No Neo4j, ChromaDB, IFCB-10K, external dataset, frozen model/SHAP artifacts, or frontend files were accessed or modified.

## Sources consulted

- Elsevier/ScienceDirect and PubMed for refs. 1–2.
- Emerald-linked RePEc record for ref. 3.
- Publisher record for ref. 6.
- Proceedings metadata for ref. 7.
- IEEE Xplore and institutional publisher copy for ref. 10.
- Springer Nature for ref. 13.
- ACL Anthology for ref. 14.
- NeurIPS proceedings for ref. 15.
- IOS Press/SAGE proceedings record and PDF for ref. 16.
- Northwestern law journal record for ref. 17.
- RBI official consolidated page, amendment notifications and circular index for refs. 19, 31 and 32.
- Gazette/MeitY listing for ref. 25.
- Official vendor product pages for refs. 27–29.
