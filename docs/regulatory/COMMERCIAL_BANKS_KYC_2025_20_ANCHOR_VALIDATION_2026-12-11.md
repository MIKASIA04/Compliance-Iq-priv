# Commercial Banks KYC Directions 2025 — 20-anchor source validation

**Validation date:** 2026-12-11  
**Instrument:** Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025  
**Identifier:** RBI/DOR/2025-26/169; DOR.AML.REC.No.88/14.01.002/2025-26  
**Issued:** 2025-11-28  
**Official consolidated page inspected:** https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141  
**Consolidation marker displayed by RBI:** Updated as on 2026-11-27  
**Scope:** The 20 current KYC anchors (K01–K20) in `Backend/data/eval/make_questions.py`, checked only against the Commercial Banks instrument above.

## Result

All 20 current anchor strings were located in the official RBI consolidated text at the provisions listed below. This is a source-presence and provision-location check. It is **not** a human legal opinion, a full semantic validation of each question/answer, a PDF extraction/hash audit, or a live retrieval evaluation. No claim is made that the 20 anchors have passed independent legal review.

| ID | Anchor topic | Current source provision | Result |
|---|---|---|---|
| K01 | V-CIP definition | Chapter I, paragraph 5(2)(xvi) | Present |
| K02 | Beneficial owner — company | Chapter I, paragraph 5(1)(iv)(a) | Present |
| K03 | Beneficial owner — partnership | Chapter I, paragraph 5(1)(iv)(b) | Present |
| K04 | Beneficial owner — unincorporated association/body of individuals | Chapter I, paragraph 5(1)(iv)(c) | Present |
| K05 | PEP account opening | Chapter VI, paragraph 45 | Present |
| K06 | Principal Officer definition | Chapter I, paragraph 5(1)(xvii) | Present |
| K07 | Designated Director definition | Chapter I, paragraph 5(1)(vii) | Present |
| K08 | Correspondent relationship with shell bank | Chapter X, paragraph 73(7) | Present |
| K09 | Low-risk periodic KYC updation interval | Chapter VI, paragraph 48(1) | Present |
| K10 | Monitoring accounts of marketing firms | Chapter VI, paragraph 41(2) | Present |
| K11 | Non-face-to-face customer definition | Chapter I, paragraph 5(2)(x) | Present |
| K12 | Walk-in customer definition | Chapter I, paragraph 5(2)(iv) | Present |
| K13 | UCIC allotment | Chapter X, paragraph 70 | Present |
| K14 | Correspondent banking definition | Chapter I, paragraph 5(2)(ii) | Present |
| K15 | Action on a Section 12A WMD Act freeze order | Chapter X, paragraph 57(8) | Present |
| K16 | Small accounts cross-reference | Chapter I, paragraph 5(1)(xix), read with Chapter VI, paragraph 28 | Present |
| K17 | Batch transfer definition | Chapter I, paragraph 5(2)(xvii)(a) | Present |
| K18 | CKYCR definition | Chapter I, paragraph 5(1)(vi) | Present |
| K19 | Bank's ultimate CDD/EDD responsibility when relying on a third party | Chapter V, paragraph 22(5) | Present |
| K20 | High-risk periodic KYC updation interval | Chapter VI, paragraph 48(1) | Present |

## Scope and interpretation controls

1. This validation set is exactly K01–K20. It does not validate the 15 PMLA anchors, 16 DPDP anchors, historical KYC comparator strings, fraud-direction anchors, or the separate 180-entry regulatory matrix.
2. The applicable institution scope is **Commercial Banks** as defined in paragraph 3 of the Directions. The instrument expressly excludes Small Finance Banks, Payments Banks and Local Area Banks from that definition. Separate institution-specific KYC instruments must not be substituted for this source.
3. The RBI page displays the consolidated text as updated on 27 November 2026. That page update marker is not itself the commencement date of every individual provision or amendment.
4. K05 has the same generic PEP-option phrase in the historical and current anchor fields. Its presence in the current source is confirmed at paragraph 45, but that phrase alone cannot distinguish editions; temporal evaluation must use edition-specific document metadata and surrounding text.
5. K16's current anchor refers to small accounts in paragraph 28. The current instrument also cross-refers to paragraph 28 in its small-account definition and applicability proviso. The old paragraph-23 comparator is not the current cross-reference.
6. “Present” means the current anchor phrase or its source clause was located in the official consolidated page. It does not certify that the anchor is sufficiently discriminative for retrieval, that a generated answer is legally complete, or that all exceptions/provisos have been captured.

## Paper-ready scope statement

> The 20 current KYC evaluation anchors were checked against the Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (RBI/DOR/2025-26/169, issued 28 November 2025; RBI consolidated page updated as on 27 November 2026). This KYC validation scope is limited to the Commercial Banks instrument and does not combine the separate Small Finance Banks, Payments Banks, Local Area Banks or other institution-specific directions. The broader 180-entry regulatory matrix is maintained as a separate research inventory and is not represented as the source corpus for these 20 KYC anchors. The check establishes source presence and provision location only; independent human legal/semantic validation and live retrieval evaluation remain separate activities.

## Reproducibility and preservation

- Source inspected: official RBI master-direction HTML page linked above.
- The source page identifies the instrument, RBI reference, issue date and consolidation marker at its heading.
- This note does not claim a downloaded-PDF SHA-256 or a paragraph-level source-PDF archival check.
- No Neo4j connection, graph query, graph write or migration was performed.
- No ChromaDB connection, query, rebuild or collection mutation was performed.
- No IFCB-10K, external dataset, frozen model/SHAP artifact, original training data or frontend file was modified.
- The 180-entry matrix was not altered.
