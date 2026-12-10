# Commercial Banks KYC Directions 2025 — 20-anchor source-scope audit

**Audit date:** 2026-12-11  
**Instrument:** Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025  
**Base identifier:** RBI/DOR/2025-26/169; DOR.AML.REC.No.88/14.01.002/2025-26  
**Issued:** 2025-11-28  
**Official consolidated page:** https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141  
**RBI consolidated page:** Updated as on November 27, 2026. RBI's Previous Versions page exposes the September 18, 2026 edition as a historical snapshot. The current RBI page's live search-indexed header confirms the November 27, 2026 consolidated version.  
**Scope:** K01–K20 only, from the current KYC set in `Backend/data/eval/make_questions.py`.

## Audit status

<badge>Not a legal opinion</badge>

The RBI source identity, issue date, Commercial Banks applicability and amendment instruments have been checked. The accessible RBI master-direction HTML snapshot labels itself updated on December 29, 2025. Separate 2026 amendments have been identified, but an archived fully consolidated post-amendment PDF/text and checksum are not yet retained in this repository. The 20 current anchor topics have been mapped to their provision locations in the available RBI consolidated text.

**What this establishes:** source identity, institution scope, and provision-location support for each current K01–K20 anchor.

**What this does not establish:** independent legal advice, complete semantic adequacy of each question/answer, human legal sign-off, retrieval precision/recall, or live Neo4j/Chroma evaluation. A short phrase anchor can occur in the right provision while still being insufficient to retrieve all material qualifications, thresholds, exceptions or procedural steps.

## K01–K20 provision-location register

| ID | Anchor topic | RBI provision | Source-location status | Content caveat |
|---|---|---|---|---|
| K01 | V-CIP definition | Chapter I, paragraph 5(2)(xvi) | Located | Definition continues with process characteristics and equivalence to face-to-face CIP; the short anchor is not the full definition. |
| K02 | Beneficial owner — company | Chapter I, paragraph 5(1)(iv)(a) and its explanation | Located | The answer must include controlling ownership interest (>10%) and control through other means; phrase presence alone is incomplete. |
| K03 | Beneficial owner — partnership | Chapter I, paragraph 5(1)(iv)(b) | Located | The answer must include >10% capital/profits or control through other means. |
| K04 | Beneficial owner — unincorporated association/body of individuals | Chapter I, paragraph 5(1)(iv)(c) | Located | The answer must include >15% property/capital/profits; the clause also explains “body of individuals”. |
| K05 | PEP account opening | Chapter VI, paragraph 45 | Located | The option to establish a relationship is conditional on risk systems, source-of-funds/wealth measures, senior-management approval and ongoing enhanced monitoring; family/close associates are covered. |
| K06 | Principal Officer definition | Chapter I, paragraph 5(1)(xvii) | Located | Definition identifies the bank's nominated management-level officer responsible for Rule 8 information. |
| K07 | Designated Director definition | Chapter I, paragraph 5(1)(vii) | Located | Definition includes the Managing Director or whole-time Director duly authorised by the Board. |
| K08 | Correspondent relationship with shell bank | Chapter X, paragraph 73(7) | Located | Adjacent paragraph 73(8) separately requires respondent banks not to permit their accounts to be used by shell banks. |
| K09 | Low-risk periodic KYC updation interval | Chapter VI, paragraph 42(1), read with 42(2) | Located | Baseline low-risk interval is at least once in 10 years; paragraph 42(2)'s temporary accommodation refers to 30 June 2026 and must not be presented as a live future extension after that date. |
| K10 | Monitoring accounts of marketing firms | Chapter VI, paragraph 41(2) | Located | Text specifically highlights Multi-level Marketing (MLM) company accounts and is followed by an explanation on intensified high-risk monitoring. |
| K11 | Non-face-to-face customer definition | Chapter I, paragraph 5(2)(x) | Located | Definition refers to opening without visiting a branch/offices or meeting bank officials. |
| K12 | Walk-in customer definition | Chapter I, paragraph 5(2)(iv) | Located | Definition requires no account-based relationship and a transaction with the bank. |
| K13 | UCIC allotment | Chapter X, paragraph 70 | Located | Paragraph 71 separately provides an option not to issue UCIC to all walk-in/occasional customers subject to adequate identification and frequent-transaction controls. |
| K14 | Correspondent banking definition | Chapter I, paragraph 5(2)(ii) | Located | Definition describes provision of banking services by correspondent bank to respondent bank; examples follow. |
| K15 | Action on a Section 12A WMD Act freeze order | Chapter X, paragraph 57(8) | Located | This is specifically an order from the CNO; paragraph 57(7) separately addresses the bank's own prevention action on the stated belief threshold. |
| K16 | Small accounts cross-reference | Chapter I, paragraph 5(1)(xix), read with Chapter VI, paragraph 28 | Located | Definition and operational limitations are in separate provisions; answer should not stop at the cross-reference. |
| K17 | Batch transfer definition | Chapter I, paragraph 5(2)(xvii)(a) | Located | The definition describes multiple individual wire transfers sent to the same financial institutions, potentially for different persons. |
| K18 | CKYCR definition | Chapter I, paragraph 5(1)(vi) | Located | Definition concerns receipt, storage, safeguarding and retrieval of customer KYC records in digital form. |
| K19 | Bank's ultimate CDD/EDD responsibility when relying on a third party | Chapter V, paragraph 22(5) | Located | The paragraph's third-party reliance conditions in 22(1)–(4) remain material context. |
| K20 | High-risk periodic KYC updation interval | Chapter VI, paragraph 42(1) | Located | Baseline high-risk interval is at least once every two years; medium-risk and low-risk intervals are also in the same clause. |

## Amendment lineage and temporal treatment

### Base Directions

The base Directions were issued on 28 November 2025 and state that they take effect on the day they are placed on RBI's official website. Paragraph 3 limits this instrument to Commercial Banks as defined there; the definition excludes Small Finance Banks, Payment Banks and Local Area Banks.

### 29 December 2025 amendment

The RBI consolidated history records a 29 December 2025 amendment. It must be treated as a separate amendment event in provenance metadata, even where the current consolidated text is read as a single document.

### 29 December 2025 amendment

The **Commercial Banks – Know Your Customer Amendment Directions, 2025**, RBI/2025-26/166, DOR.AML.REC.370/14.01.002/2025-26, dated 29 December 2025, inserted an explanation after paragraph 65(10) clarifying responsibility for CKYCR uploads/downloads. The last RE that uploads or updates the record remains responsible for identity/address verification; a bank relying on current compliant CKYCR records need not re-verify identity/address, but remains responsible for the other CDD requirements. This is relevant context for CKYCR and must be retained in version-aware answer evidence.

Official source: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13242&Mode=0

### 18 September 2026 amendment

The **Commercial Banks – Know Your Customer Amendment Directions, 2026**, RBI/2026-27/257, DOR.AML.REC.226/14.01.002/2026-27, dated 18 September 2026, substituted paragraph 5(1)(v) (Certified Copy) and extended the specified certified-copy facility to Foreign Portfolio Investors. It came into force immediately. It does not amend the substantive clauses used by K01–K20, but it is part of the source's version lineage.

Official source: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0

### 27 November 2026 second amendment

The **Commercial Banks – Know Your Customer Second Amendment Directions, 2026**, RBI/2026-27/311, DoR.AML.REC.No.263/14-01-001/2026-27, dated 27 November 2026, inserts definitions for Debit Hold and highly suspicious accounts/transactions and substitutes the money-mule / suspected-fraud SOP provision. It comes into effect on **1 July 2027, or on an earlier date a bank may decide to implement the SOP**.

Official source: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx/Scripts/BS_CircularIndexDisplay.aspx?Id=13763

The November amendment inserts alphanumeric clauses (e.g. (via), (viia)) rather than renumbering the existing K01–K20 definition clauses. Its SOP is a future/optional commencement item and is not treated as universally operative on 27 November 2026. The RBI consolidation marker is not itself the effective date of every amended provision.

## KYC scope controls

1. This evaluation subset is exactly K01–K20. It does not validate the 15 PMLA anchors, 16 DPDP anchors, historical KYC comparator strings, fraud-direction anchors, or the separate 180-entry regulatory research matrix.
2. The KYC source for this subset is the Commercial Banks instrument only. Do not substitute separate SFB, Payments Bank, LAB, RRB, UCB, RCB, NBFC or AIFI directions.
3. The broader 180-entry matrix remains a separate research inventory and must not be described as the source corpus for these 20 anchors.
4. The base Directions came into effect on the day they were placed on RBI's official website. Later amendments have their own commencement terms.
5. The low-risk KYC temporary accommodation in paragraph 42(2) references 30 June 2026. As at this audit date (11 December 2026), that date has passed; do not imply the temporary extension remains open.
6. RBI's current consolidated page is labelled updated on 27 November 2026. The original source PDF and amendment artifacts still need to be downloaded, hashed and archived independently for a reproducible corpus snapshot.
7. Exact phrase presence and provision location do not establish semantic sufficiency, legal applicability to every institution, retrieval quality or answer completeness.

## Paper-ready scope statement

> The KYC evaluation subset comprises 20 questions (K01–K20) scoped exclusively to the Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (RBI/DOR/2025-26/169, issued 28 November 2025). The provision locations were checked against RBI's consolidated master-direction page marked updated as on 27 November 2026, with the 18 September and 27 November 2026 amendment instruments treated as separate version events. The 27 November 2026 second amendment introduces a money-mule / suspected-fraud account SOP with commencement from 1 July 2027 or an earlier date elected by a bank; that future/optional commencement is not treated as already operative by default. Separate institution-specific KYC instruments are outside this 20-question source scope. The broader 180-entry regulatory matrix is maintained as a separate research inventory. Provision-location checks do not substitute for independent human legal/semantic validation or live retrieval evaluation.

## Reproducibility and preservation

- Official RBI consolidated page: https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- RBI Previous Versions record (18 September 2026 edition): https://www.rbi.org.in/scripts/NotificationPreVersion.aspx?Histid=319&id=13141
- Official 29 December 2025 amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13242&Mode=0
- Official 18 September 2026 amendment: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0
- Official 27 November 2026 second amendment: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx/Scripts/BS_CircularIndexDisplay.aspx?Id=13763
- RBI's current master-direction page is identified as “Updated as on November 27, 2026”; its previous-version page exposes the September 18, 2026 snapshot. The 29 December 2025 CKYCR amendment and later amendments are listed separately above.
- A downloaded source PDF, SHA-256 digest and archived retrieval timestamp have not been recorded in this change.
- No Neo4j connection, graph query, graph write or migration was performed.
- No ChromaDB connection, query, rebuild or collection mutation was performed.
- No IFCB-10K, external dataset, frozen model/SHAP artifact, original training data or frontend file was modified.
- The 180-entry matrix was not altered.
- Human legal/semantic validation and live retrieval evaluation remain pending.
