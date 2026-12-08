# RBI KYC Source Audit — evidence register

**Prepared:** 2026-12-08  
**Purpose:** Source inventory for ComplianceIQ regulation-corpus reconciliation.  
**Status:** Research register only; this file does not certify legal completeness or authorize registry/graph writes.

## 1. Key finding

The RBI's 2025 KYC framework is institution-specific. The Commercial Banks Directions expressly define commercial banks to exclude Small Finance Banks, Payments Banks and Local Area Banks. The separate SFB, Payments Banks, Regional Rural Banks, Urban Co-operative Banks, Rural Co-operative Banks, NBFC and AIFI directions must not be collapsed into one generic commercial-bank instrument.

The RBI's official amendment index also lists 29 December 2025 KYC Amendment Directions for Commercial Banks, Urban Co-operative Banks, Small Finance Banks, Rural Co-operative Banks, Regional Rural Banks, Payments Banks, NBFCs, Local Area Banks, Asset Reconstruction Companies and AIFIs. Each amendment must be represented as a distinct source/version event and reviewed against its base direction before it is indexed.

## 2. Primary RBI source inventory

| Institution class | Primary direction / source evidence | Issue date / source update shown by RBI | Applicability evidence |
|---|---|---|---|
| Commercial Banks | RBI/DOR/2025-26/169; DOR.AML.REC.No.88/14.01.002/2025-26 | 28 Nov 2025; page says updated 27 Nov 2026 | Applies to commercial banks; expressly excludes SFBs, Payments Banks and Local Area Banks |
| Small Finance Banks | RBI/DOR/2025-26/200; DOR.AML.REC.No.119/14.01.007/2025-26 | 28 Nov 2025; page says updated 27 Nov 2026 | Applies to Small Finance Banks |
| Payments Banks | RBI/DOR/2025-26/218; DOR.AML.REC.No.137/14.01.009/2025-26 | 28 Nov 2025; page says updated 27 Nov 2026 | Applies to Payments Banks |
| Regional Rural Banks | RBI/DOR/2025-26/266; DOR.AML.REC.No.185/14.01.004/2025-26 | 28 Nov 2025; page says updated 27 Nov 2026 | Applies to Regional Rural Banks |
| Urban Co-operative Banks | RBI/DOR/2025-26/291; DOR.AML.REC.No.210/14.01.006/2025-26 | 28 Nov 2025; page says updated 27 Nov 2026 | Applies to Urban Co-operative Banks / Primary Co-operative Banks |
| Rural Co-operative Banks | RBI/DOR/2025-26/316; DOR.AML.REC.No.235/14.01.005/2025-26 | 28 Nov 2025; page says updated 18 Sep 2026 | Applies to State Co-operative Banks and Central Co-operative Banks |
| NBFCs | RBI/DOR/2025-26/361; DOR.AML.REC.No.280/14.01.003/2025-26 | 28 Nov 2025; page says updated 29 Dec 2025 | Applies to NBFC categories, subject to the stated exclusion for NBFCs without customer interface |
| All India Financial Institutions | RBI/DOR/2025-26/335; DOR.AML.REC.No.254/14.01.011/2025-26 | 28 Nov 2025; page says updated 29 Dec 2025 | Applies to EXIM Bank, NABARD, SIDBI, NHB and NaBFID |
| Local Area Banks | Listed in RBI's 29 Dec 2025 KYC amendment index | Amendment index confirms a separate LAB amendment instrument | Base direction and applicability wording still need to be captured from its own RBI master-direction page |
| Asset Reconstruction Companies | Listed in RBI's 29 Dec 2025 KYC amendment index | Amendment index confirms a separate ARC amendment instrument | Base direction and applicability wording still need to be captured from its own RBI master-direction page |

## 3. Amendment evidence already identified

- **29 Dec 2025 — NBFC KYC Amendment Directions:** RBI/2025-26/160, DOR.AML.REC.364/14.01.003/2025-26. It inserts an explanation into paragraph 63 concerning responsibility for verifying identity/address records uploaded to CKYCR, while preserving the downloading NBFC's responsibility for other CDD obligations.
- **29 Dec 2025 — Payments Banks KYC Amendment Directions:** RBI/2025-26/161, DOR.AML.REC.365/14.01.009/2025-26. It inserts a corresponding CKYCR responsibility explanation into paragraph 65.
- **29 Dec 2025 — RBI amendment index:** lists separate amendment instruments for Commercial Banks, UCBs, SFBs, RCBs, RRBs, Payments Banks, NBFCs, LABs, ARCs and AIFIs. Individual text and paragraph-level changes must be captured before treating each amendment as incorporated.
- **12 Jun 2025 — KYC Amendment Directions:** RBI/2025-26/51, DOR.AML.REC.30/14.01.001/2025-26, modifies the 2016 Master Direction. This predates the new institution-specific 2025 directions and must not be assumed to be a substitute for the later instruments.
- **12 Jun 2025 — Updation/Periodic Updation of KYC revised instructions:** RBI/2025-26/53, DOR.AML.REC.31/14.01.001/2025-26. This is a separate circular summarising revised KYC updation instructions and should be linked as related guidance, not silently represented as a full replacement Master Direction.

## 4. Official RBI pages consulted

- Commercial Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- Small Finance Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13109
- Payments Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090
- Regional Rural Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13040
- Urban Co-operative Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014
- Rural Co-operative Banks KYC Directions 2025: https://rbi.org.in/SCRIPTs/BS_ViewMasDirections.aspx?id=12988
- NBFC KYC Directions 2025: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12943&Mode=0
- NBFC KYC Amendment Directions 2025: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13236
- Payments Banks KYC Amendment Directions 2025: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13237&Mode=0
- AIFI KYC Directions 2025: https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=12969
- RBI KYC amendment index: https://rbi.org.in/Scripts/Fs_AmendmentDirections.aspx
- 12 Jun 2025 KYC Amendment Directions: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12866
- 12 Jun 2025 revised KYC updation instructions: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12865

## 5. Required next steps before code or graph changes

1. Download and archive each base direction and each applicable amendment/corrigendum as separate source files with retrieval date and SHA-256.
2. Capture the full repeal/saving clauses and exact effective/commencement provisions for each institution class.
3. Resolve Local Area Bank and Asset Reconstruction Company base directions from their own RBI pages; the amendment index alone is not sufficient to construct a canonical base record.
4. Compare each institution-specific instrument's repeal/saving clause with the predecessor instrument. Do not assume that every class supersedes the same 2016 source or on an identical date.
5. Record paragraph-level amendment overlays and whether the RBI master-direction page is already consolidated through the amendment date.
6. Add canonical IDs, institution scopes, effective dates and supersession relationships only after steps 1–5 are complete.
7. Verify extracted PDF metadata and ChromaDB document IDs against this evidence register before rebuilding any collection.

## 6. Explicit limitations

- This register is a source inventory, not a legal opinion.
- A page's “Updated as on” date is a consolidation/update marker; it is not automatically the instrument's original commencement date.
- The RBI amendment index establishes that separate amendment instruments exist; it does not, by itself, establish their complete text or exact effects.
- No source PDFs were downloaded or indexed in this change.
- No regulation registry, ChromaDB collection, Neo4j database, frozen ML artifact, IFCB-10K data, or frontend source was modified.
