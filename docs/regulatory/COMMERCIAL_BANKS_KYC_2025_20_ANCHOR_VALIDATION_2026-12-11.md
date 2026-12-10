# Commercial Banks KYC Directions 2025 — 20-anchor source-scope audit

**Audit date:** 2026-12-11  
**Instrument:** Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025  
**Base identifier:** RBI/DOR/2025-26/169; DOR.AML.REC.No.88/14.01.002/2025-26  
**Issued:** 2025-11-28  
**Official consolidated page:** https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141  
**Consolidation marker:** Updated as on 2026-11-27  
**Scope:** K01–K20 only, from the current KYC set in `Backend/data/eval/make_questions.py`.

## Audit status — source scope confirmed; per-anchor legal review pending

The RBI source identity, issue date, current consolidation marker, and Commercial Banks applicability have been verified. The official page states that the Directions apply to Commercial Banks and expressly excludes Small Finance Banks, Payment Banks and Local Area Banks from that defined class.

The 20 anchor topics are retained as the scope of the next source review. **This note does not certify all 20 as legally validated or provision-located.** The earlier draft table of paragraph locators was not supported by a complete recorded per-anchor evidence trail and is deliberately withdrawn rather than presented as established fact. Each locator must be rechecked against the full current RBI text and amendment overlays before it is restored.

## Later amendments and commencement

RBI issued the **Commercial Banks – Know Your Customer Amendment Directions, 2026**, RBI/2026-27/257, on 18 September 2026. It extends the certified-copy facility for specified non-resident customers to Foreign Portfolio Investors and is effective immediately. Official source: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0

RBI then issued the **Commercial Banks – Know Your Customer Second Amendment Directions, 2026**, RBI/2026-27/311, DoR.AML.REC.No.263/14-01-001/2026-27, on 27 November 2026. It adds definitions and a Standard Operating Procedure for highly suspicious accounts, suspected money-mule activity and related fraud/terrorist-financing concerns, including debit holds. It comes into effect from **1 July 2027, or an earlier date chosen by an individual bank for implementing the SOP**. Official source: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx/Scripts/BS_CircularIndexDisplay.aspx?Id=13763

The consolidated master-direction page is marked updated as on 27 November 2026. That update marker must not be mistaken for the commencement date of the SOP provisions. RBI's page also identifies inserted text and footnotes tied to the 18 September and 27 November 2026 amendments. Each affected clause must be checked against the relevant amendment and commencement rule.

## K01–K20 review register

The following table records the anchor scope only. Paragraph locators and legal-validation status remain pending until each exact clause, surrounding provisos, and amendment status are captured in a per-anchor evidence log.

| ID | Anchor topic | Review status |
|---|---|---|
| K01 | V-CIP definition | Pending clause-level verification |
| K02 | Beneficial owner — company | Pending clause-level verification |
| K03 | Beneficial owner — partnership | Pending clause-level verification |
| K04 | Beneficial owner — unincorporated association/body of individuals | Pending clause-level verification |
| K05 | PEP account opening | Pending clause-level verification; phrase shared with historical comparator, so phrase match alone cannot establish edition |
| K06 | Principal Officer definition | Pending clause-level verification |
| K07 | Designated Director definition | Pending clause-level verification |
| K08 | Correspondent relationship with shell bank | Pending clause-level verification |
| K09 | Low-risk periodic KYC updation interval | Pending clause-level verification |
| K10 | Monitoring accounts of marketing firms | Pending clause-level verification |
| K11 | Non-face-to-face customer definition | Pending clause-level verification |
| K12 | Walk-in customer definition | Pending clause-level verification |
| K13 | UCIC allotment | Pending clause-level verification |
| K14 | Correspondent banking definition | Pending clause-level verification |
| K15 | Action on a Section 12A WMD Act freeze order | Pending clause-level verification |
| K16 | Small accounts cross-reference | Pending clause-level verification; current text and old comparator must be checked separately |
| K17 | Batch transfer definition | Pending clause-level verification |
| K18 | CKYCR definition | Pending clause-level verification |
| K19 | Bank's ultimate CDD/EDD responsibility when relying on a third party | Pending clause-level verification |
| K20 | High-risk periodic KYC updation interval | Pending clause-level verification |

## Scope controls

1. The evaluation subset is exactly K01–K20. It does not validate the 15 PMLA anchors, 16 DPDP anchors, historical KYC comparator strings, fraud-direction anchors, or the separate 180-entry regulatory research matrix.
2. The KYC source for this subset is the Commercial Banks instrument only. Do not substitute the separate SFB, Payments Bank, LAB, RRB, UCB, RCB, NBFC or AIFI directions.
3. The broader 180-entry matrix remains a separate research inventory and must not be described as the source corpus for these 20 anchors.
4. The base Directions came into effect on the day they were placed on RBI's official website. Later amendments have their own commencement terms. In particular, the 27 November 2026 money-mule SOP amendment is effective 1 July 2027 or earlier at a bank's election.
5. The RBI page's “Updated as on” date is a consolidation marker, not a universal provision commencement date.
6. Exact phrase presence is not sufficient to establish edition identity, legal applicability, semantic correctness, retrieval quality or answer completeness.

## Paper-ready scope statement

> The KYC evaluation subset comprises 20 questions (K01–K20) scoped exclusively to the Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (RBI/DOR/2025-26/169, issued 28 November 2025). The source was checked against RBI's consolidated master-direction page updated as on 27 November 2026, which incorporates subsequent amendments, including the 18 September 2026 amendment and the Commercial Banks Second Amendment Directions, 2026. The latter introduces a money-mule / suspected-fraud account SOP with commencement from 1 July 2027 or an earlier date elected by a bank; this future/optional commencement is not treated as already operative by default. Separate institution-specific KYC instruments are outside this 20-question source scope. The broader 180-entry regulatory matrix is maintained as a separate research inventory. Per-anchor clause verification and human legal/semantic review are reported separately and are not inferred from phrase-presence checks.

## Reproducibility and preservation

- Official RBI HTML master-direction page and official RBI amendment circulars identified above.
- A downloaded source PDF, SHA-256 digest, archived retrieval timestamp and paragraph-level evidence capture have not yet been recorded in this change.
- No Neo4j connection, graph query, graph write or migration was performed.
- No ChromaDB connection, query, rebuild or collection mutation was performed.
- No IFCB-10K, external dataset, frozen model/SHAP artifact, original training data or frontend file was modified.
- The 180-entry matrix was not altered.
- Human legal/semantic validation and live retrieval evaluation remain pending.
