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

The RBI source identity, issue date, Commercial Banks applicability and amendment instruments have been checked. RBI's current master-direction page and previous-version metadata identify a November 27, 2026 consolidation, with a September 18, 2026 prior snapshot. The source artifact actually downloaded and hashed for the evaluation corpus is not yet retained in this repository; therefore this note records the official page/version metadata and amendment overlays, not a reproducible archived source snapshot. The 20 current anchor topics have been mapped to provision locations.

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
| K07 | Designated Director definition | Chapter I, paragraph 5(1)(vii) (definition); Chapter X, paragraph 14(1)–(3) (designation, Board nomination and restrictions) | Located | Keep the definition separate from paragraph 14's designation/notification requirements; both may be needed for a complete answer. |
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
5. The low-risk KYC temporary accommodation in paragraph 42(2) references 30 June 2026. The 30 June 2026 limb has passed, but the alternative one-year-after-due-date limb may still apply; calculate the applicable date for each account rather than treating all accommodations as expired.
6. The current RBI master-direction page is labelled updated on 27 November 2026. The original source PDF and amendment artifacts still need to be downloaded, hashed and archived independently for a reproducible corpus snapshot.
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


## Anchor implementation cross-check — phrase-audit findings (11 December 2026)

The repository's checked-in automated report `Backend/results/ANCHOR_AUDIT_TRIAGE_REPORT.md` records 71 phrase-audit records: 28 heuristic passes, 21 version-ambiguous KYC matches, 13 not-found phrases, 6 version-ambiguous reviews and 3 low-overlap reviews. These are lexical triage outcomes, not accuracy or legal-validation scores.

### KYC current-anchor phrases requiring repair or source-text inspection

The report lists the following current KYC anchor strings as not found in the mapped chunks:

| ID | Phrase-audit outcome | Safe next action |
|---|---|---|
| K01 | Current phrase not found | Re-extract the V-CIP definition and replace the paraphrased facial-recognition phrase with a faithful source excerpt. |
| K06 | Current phrase not found | Recheck the Principal Officer definition against the source; do not use a paraphrase as an exact phrase anchor. |
| K07 | Current phrase not found | Recheck the Designated Director definition and its Board-authorisation wording. |
| K09 | Current phrase not found | Inspect the current periodic-updation clause; keep the low-risk interval question distinct from medium-risk and temporary accommodation text. |
| K10 | Current phrase not found | Inspect the marketing-firm/MLM monitoring clause and preserve its surrounding risk-monitoring context. |
| K11 | Current phrase not found | Re-extract the non-face-to-face customer definition; verify the exact branch/offices wording. |
| K12 | Current phrase not found | Re-extract the walk-in customer definition and preserve both elements: no account-based relationship and a transaction. |
| K13 | Current phrase not found | Re-extract the UCIC clause; check the precise customer classes and the following walk-in/occasional-customer qualification. |
| K15 | Current phrase not found | Re-extract paragraph 57(8), keeping the CNO order condition distinct from the bank's own prevention duty in 57(7). |
| K16 | Current phrase not found | Reconcile the small-account definition's cross-reference with the operational paragraph; do not silently change the question's target. |
| K19 | Current phrase not found | Recheck paragraph 22(5); the exact text and defined regulated-entity terminology must be retained. |

K08's current phrase is also reported not found; its provision-location is paragraph 73(7). Re-extract the clause and its adjacent paragraph 73(8), which separately prohibits respondent-bank accounts from being used by shell banks.

The current K09 and K20 anchor strings in `make_questions.py` should be reviewed together: K09 asks only for the low-risk interval, while K20 asks the high-risk interval but its stored phrase also includes medium-risk wording. This is acceptable only if the gold evidence explicitly expects the full paragraph and the evaluator scores the relevant passage rather than exact phrase alone.

### Question wording / gold-evidence cautions

- K05's PEP question should be scored against the complete conditional controls in paragraph 45, not merely the shared phrase “option of establishing a relationship”; that phrase is version-ambiguous in the historical comparator audit.
- K13 should not imply UCIC must be issued to every occasional/walk-in customer without paragraph 71's qualification.
- K15 must distinguish an order from the CNO under paragraph 57(8) from the separate bank-initiated preventive action in paragraph 57(7).
- K16 should require both the definition/cross-reference and paragraph 28 operational constraints.
- K19 must include the conditions governing third-party reliance in paragraphs 22(1)–(4), not just ultimate responsibility under 22(5).

### Provenance blocker

The existing phrase-audit report says all KYC chunks use the generic source label `Rbi Kyc Master Direction`, making 2016 and 2025 source-edition matches indistinguishable. Consequently, even a phrase hit cannot be treated as evidence that the correct edition was retrieved. Do not alter extraction allow-lists, rebuild ChromaDB, or overwrite indexed corpora as part of this offline correction. First preserve the exact RBI source artifacts, assign immutable edition-specific source IDs, and test the metadata mapping on a separate snapshot.

**Status after this cross-check:** the 20 provision locations are mapped; the KYC anchor phrase set is not fully validated. The report's 13 not-found records include 12 current KYC phrase entries (K01, K06, K07, K08, K09, K10, K11, K12, K13, K15, K16 and K19); this count is a phrase-level failure count, not 12 absent legal provisions.


## Targeted official-text cross-check — additional KYC provisions — 11 December 2026

A further read-only check was performed against the current RBI Commercial Banks KYC page and the September 18, 2026 previous-version page. The following current-page extracts directly support the mapped provision locations and key caveats:

| Anchor | Current RBI text checked | Result and remaining semantic boundary |
|---|---|---|
| K08 | Paragraph 73(7): bank shall not enter into or continue a correspondent relationship with a shell bank; paragraph 73(8) separately prohibits respondent-bank accounts being used by shell banks. | Direct source text confirms the two distinct prohibitions. The benchmark question should be bank-scoped, not “regulated entity”. |
| K09 | Paragraph 42(1) sets low-risk periodic KYC at least once every 10 years. Paragraph 42(2) refers to a temporary accommodation ending on 30 June 2026 or one year after due date, whichever is later. | Direct text confirms the 10-year baseline. The temporary provision is conditional and must be interpreted using the date the KYC fell due; do not simply say every temporary accommodation expired on 30 June 2026. |
| K10 | Paragraph 41(2) requires close monitoring of marketing-firm accounts, especially MLM companies; the explanation describes high-risk intensified monitoring and illustrative indicators. | Direct source text confirms the target provision and shows why a bare lexical hit is insufficient. |
| K12 | Chapter I definition: walk-in customer has no account-based relationship with the bank but undertakes transactions with it. | Direct text confirms both required elements. |
| K13 | Paragraph 70 requires UCIC when entering new relationships with individual customers and for existing individual customers; paragraph 71 permits an option not to issue UCIC to all walk-in/occasional customers if frequent customers are identified and allotted UCIC. | Direct text confirms the exception and guards against an overbroad “every customer/transaction” interpretation. |
| K15 | Paragraph 57(8) requires the bank, without delay, to act on a Section 12A freeze order received from the CNO; paragraph 57(7) separately concerns bank-initiated prevention where the specified reasons-to-believe threshold is met. | Direct text confirms the distinction. The question must identify the CNO order rather than conflate it with paragraph 57(7). |
| K17 | Paragraph 74(1)(ii) defines the batch-transfer context as several individual cross-border wire transfers from a single originator bundled in a batch file for transmission to beneficiaries. | Direct text confirms that the anchor's “different persons” paraphrase is not the complete operative formulation; use the exact single-originator/batch-file wording. |
| K20 | Paragraph 42(1) sets high-risk at least every two years, medium-risk every eight years and low-risk every ten years, from account opening/last KYC updation. | Direct text confirms the high-risk two-year baseline and shows that the answer must not mix risk categories. |

Official source pages:
- Current Commercial Banks KYC Directions: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- September 18, 2026 previous-version snapshot: https://www.rbi.org.in/scripts/NotificationPreVersion.aspx?Histid=319&id=13141

### What this cross-check changes

This read-only pass adds direct current-source text support for the mapped provisions for K08, K09, K10, K12, K13, K15, K17 and K20. It resolves uncertainty about whether those provision locations can be found in the official source; it does **not** resolve the generic source-ID collision in the live corpus, provide a retained source PDF/hash, repair missing lexical anchors in ChromaDB, or substitute for full answer-completeness/legal review. The source text check is author desk verification, not qualified legal sign-off.

The previous ledger phrase “15 candidate/context-pending mappings” must therefore be read as 15 mappings still requiring complete paragraph/context and amendment-specific review, not as 15 provisions whose location is unknown. The current audit has a documented official-text excerpt for the eight anchors above, in addition to the earlier five targeted checks. Do not claim all 20 anchors are fully semantically validated.


## K07 provision-location reconciliation

The table entry for K07 is corrected: the **definition** of Designated Director is in Chapter I, paragraph 5(1)(vii); Chapter X, paragraph 14(1)–(3) contains the designation, Board nomination, FIU-IND notification and restrictions. Earlier wording that listed only paragraph 14 as the definition location conflated the definition with the operative designation provisions. The question/answer evaluation should preserve that distinction.


## Final seven KYC provision text checks — 11 December 2026

The remaining seven KYC anchors in the 20-question subset were checked against the official RBI page text:

| Anchor | Official provision and source text | Context requirement |
|---|---|---|
| K01 | Chapter I, paragraph 5(2)(xvi): V-CIP is an alternative method by which an authorised bank official conducts customer identification with facial recognition and CDD; it involves a seamless, secure, live, informed-consent audio-visual interaction, independent verification and an audit trail. Paragraphs 26–27 set the operational standards. | A definition-only answer is not a full process answer. Preserve both the definition and process controls; do not over-reduce the gold passage to “facial recognition”. |
| K06 | Chapter I, paragraph 5(1)(xvii): Principal Officer means the bank's nominated officer at management level responsible for furnishing information under Rule 8 of the PML Rules. Chapter X, paragraph 15 separately details responsibilities and notification. | Keep the definition separate from the broader duties in paragraph 15. |
| K07 | Chapter I, paragraph 5(1)(vii): Designated Director includes the Managing Director or a whole-time Director duly authorised by the Board. Chapter X, paragraph 14 covers Board nomination, notification to FIU-IND/RBI and the prohibition on nominating the Principal Officer. | The earlier location correction is confirmed. A complete answer may need both definition and designation rules, but they are distinct provisions. |
| K11 | Chapter I, paragraph 5(2)(x): non-face-to-face customers open accounts without visiting the bank branch/offices or meeting bank officials. | Retain both alternatives. Do not conflate this definition with the separate EDD measures for non-face-to-face onboarding in paragraph 44. |
| K16 | Chapter I, paragraph 5(1)(xix) defines a Small Account by reference to Rule 9(5) of the PML Rules; paragraph 28 sets operating limits: annual credits ₹1 lakh, monthly withdrawals/transfers ₹10,000, balance ₹50,000 (with specified exception), and further conditions including 12-month initial operation and conditional extension. | The question must specify whether it asks for definition or operational limits. A bare cross-reference is not a complete answer. |
| K18 | Chapter I, paragraph 5(1)(vi): CKYCR is an entity defined under Rule 2(1) of the PML Rules to receive, store, safeguard and retrieve KYC records in digital form. Paragraph 65 covers bank upload/sharing procedures. | Keep the definition distinct from CKYCR upload timing and bank obligations under paragraph 65. |
| K19 | Chapter V, paragraph 22(1)–(5): bank may rely on third-party CDD only subject to obtaining records, availability of copies, supervision/compliance measures and jurisdictional risk conditions; paragraph 22(5) retains ultimate responsibility with the bank. | The gold answer must include both the reliance conditions and ultimate responsibility, not only the final sentence. |

Official current-page lines supporting these mappings are visible in RBI's page text at:
- Definitions and scope: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- Current-page text includes paragraphs 5(1)(vi), 5(1)(vii), 5(1)(xvii), 5(1)(xix), 5(2)(x), 5(2)(xvi), paragraph 22 and paragraph 28.

### KYC source-check tally

All 20 KYC provision locations now have a targeted official-source text check or mapped source passage recorded in this audit. This means **20/20 provision-location checks are documented**. It does **not** mean all 20 question/answer pairs have passed full semantic evaluation: the gold answer elements, benchmark wording, and exact edition-specific corpus evidence still require review. Human legal/semantic sign-off remains pending.

### Critical unresolved version/provenance blocker

The checked-in retrieval corpus continues to use a generic KYC source label for both historical 2016 and current 2025 text. This prevents a reproducible claim that a retrieved passage belongs to the intended edition. No live corpus repair, ChromaDB rebuild, Neo4j operation, benchmark mutation or source-artifact replacement was performed. The corpus provenance issue remains an implementation blocker distinct from these offline source-location checks.


## Direct official-page retrieval correction — 11 December 2026

A direct retrieval of the official RBI master-direction page (https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141) and the RBI Master Directions index confirms the title line “Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (Updated as on November 27, 2026)” and base identifier RBI/DOR/2025-26/169, dated 28 November 2025. The RBI page footnotes identify inserted/substituted text from the 29 December 2025, 18 September 2026 and 27 November 2026 amendment instruments. The current RBI page is therefore a 27 November 2026 consolidated text; the original 28 November 2025 instrument and each amending instrument should still be preserved as distinct source events in the provenance manifest.

The directly retrieved page provides the following source locations: V-CIP definition paragraph 5(2)(xvi); company/partnership/unincorporated BO paragraph 5(1)(iv)(a)–(c); Designated Director paragraph 5(1)(vii) and paragraph 14; Principal Officer paragraph 5(1)(xvii); PEP paragraph 45; periodic KYC paragraph 42; marketing firms paragraph 41(2); shell-bank correspondent prohibition paragraph 73(7); UCIC paragraph 70; third-party reliance paragraph 22(1)–(5); and batch transfer paragraph 5(2)(xvii)(a). Page content also confirms that paragraph 42(1) prescribes 2-year high-risk, 8-year medium-risk and 10-year low-risk periodicity, while paragraph 42(2)'s low-risk temporary accommodation ends on 30 June 2026 or one year after due date, whichever is later.

The current consolidated page is an official RBI source, but a locally retained RBI-issued PDF and SHA-256 still need to be independently archived for a reproducible offline snapshot. The 20-anchor CSV must therefore retain a pending PDF archive/hash and author semantic-review status.


## Correction to the 11 December retrieval note

The current RBI master-direction page and its indexed official record identify the consolidated text as **Updated as on November 27, 2026**. The RBI Previous Versions page identifies the September 18, 2026 snapshot. The December 29, 2025 date belongs to the earlier base consolidation and to the separate CKYCR amendment instrument; it is not the current consolidated-page date. The 2026 amendment instruments are separately recorded in the lineage above and are reflected in the current RBI consolidated text. Do not use the earlier mistaken note stating that the current RBI page is updated only as of 29 December 2025.


## Direct RBI page re-check and correction of consolidation date — 11 December 2026

## Superseding correction — official RBI page date

The preceding paragraph that said the live RBI page displayed “Updated as on December 29, 2025” was an erroneous retrieval note and is withdrawn. Direct official RBI search results for the exact page ID 13141, together with the RBI Master Directions index, display **“Updated as on November 27, 2026.”** The December 29, 2025 date belongs to the first KYC amendment event, not the current consolidated page header. The current page's footnotes explicitly identify text inserted or substituted by the 29 December 2025, 18 September 2026 and 27 November 2026 instruments. The 27 November 2026 Second Amendment's SOP commencement remains 1 July 2027 or an earlier date a bank elects; publication in the consolidated page does not accelerate that commencement.

The direct page text was checked for the following key locations:
- Paragraph 5(1)(iv)(a)–(d): company, partnership, unincorporated association/body of individuals and trust beneficial-owner tests; the senior-managing-official fallback is in the following text.
- Paragraph 5(1)(vii): Designated Director definition; paragraph 14(1)–(3) separately provides Board nomination, notification and the prohibition on nominating the Principal Officer.
- Paragraph 5(1)(xvii): Principal Officer definition.
- Paragraph 5(1)(xix) and paragraph 28: small-account definition and operational limits.
- Paragraph 5(2)(ii), (iv), (x), (xvi), and (xvii)(a): correspondent banking, walk-in customer, non-face-to-face customer, V-CIP and batch transfer.
- Paragraph 22(1)–(5): conditions for third-party reliance and bank's ultimate CDD/EDD responsibility.
- Paragraph 41(2): monitoring of marketing-firm and especially MLM-company accounts.
- Paragraph 42(1)–(3): high/medium/low periodicity, low-risk temporary accommodation and updation procedures.
- Paragraph 57(7)–(8), 70–71 and 73(7)–(8): CNO order vs bank prevention; UCIC with walk-in/occasional-customer qualification; shell-bank correspondent prohibitions.

**Temporal caution:** the December 2025 page text shows paragraph 42(2)'s low-risk accommodation ending on 30 June 2026 or one year after the KYC due date, whichever is later. The November 2026 Second Amendment is a separate event and its SOP commencement must be handled separately. The 18 September 2026 amendment concerns certified-copy scope. A reproducible offline corpus must preserve each official artifact and amendment event rather than silently treating the December 2025 page as the fully amended text.

The direct webpage check supports the listed provision locations and caveats, but is not a retained PDF, cryptographic source archive or legal sign-off.



## Retrieval consistency check — 11 December 2026

A further official-source retrieval check identified a material reproducibility issue that must remain visible:

- The current RBI search-index result for master-direction ID 13141 displays the title as **Updated as on November 27, 2026**.
- A direct page open captured during this check returned a page header reading **Updated as on December 29, 2025** and the earlier paragraph 68 wording on operation of bank accounts and money mules, rather than the November 2026 debit-hold SOP text.
- The official 27 November 2026 Second Amendment instrument is independently discoverable as RBI/2026-27/311. It explicitly says it comes into effect from **July 1, 2027, or an earlier date a bank may decide to implement the SOP**, and contains the debit-hold / highly-suspicious-account / money-mule amendments.

This means the search-indexed current-page header and the page body returned by a direct retrieval were not consistent in this check. Do not describe the exact current consolidated HTML/PDF artifact as locally archived, byte-verified, or reproducibly ingested. The separate amendment instrument itself is identifiable, but that does not prove the downloaded local `rbi_kyc_2025.pdf` contains the full current consolidated text.

**Engineering response:** the isolated corpus builder now fails closed unless the supplied extracted text contains the 27-Nov-2026 consolidated header and distinctive text markers from the Second Amendment (Debit Hold, Highly Suspicious account/transaction, Money Mule Account, and the SOP commencement date). This is a content/version guard, not proof of official byte authenticity. The exact RBI consolidated artifact must still be downloaded and retained, and the page/body discrepancy resolved before a current-version corpus is declared available.

Official records checked:
- RBI master-direction page ID 13141: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- RBI Second Amendment Directions, 2026, RBI/2026-27/311: https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13763
- RBI Amendment Directions, 2026, RBI/2026-27/257: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13699

The Second Amendment's 1 July 2027 / earlier bank-elected commencement must remain distinct from the November 2026 publication date. Do not treat the SOP as universally effective immediately.



## Superseding official-page verification — 11 December 2026

A fresh official RBI-index retrieval now confirms that page ID 13141 is titled **Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (Updated as on November 27, 2026)**. Its returned text includes paragraph 68, “Highly Suspicious Transaction / Account - Standard Operating Procedure (SOP),” the debit-hold procedure and footnotes attributing inserted text to the 27 November 2026 Second Amendment. The official Second Amendment record independently confirms RBI/2026-27/311 and commencement from 1 July 2027 or an earlier date selected by a bank. The 18 September 2026 Amendment record confirms RBI/2026-27/257 and immediate effect for the certified-copy/FPI change.

This newer official result resolves the earlier retrieval inconsistency in favour of the 27 November 2026 consolidated text. The prior note about a direct page response showing the December 2025 body should be retained as a transient retrieval/cache anomaly, not treated as evidence that RBI's current source is actually stale. The current source identity and amendment text are now independently corroborated by the official master-direction page result and separate amendment instruments.

**Still outstanding:** a repository-retained exact RBI PDF/HTML snapshot, its retrieval timestamp and SHA-256, plus a reproducible extraction from that retained artifact. The official online text being verifiable does not mean the repository's existing `rbi_kyc_2025.pdf` has been proven byte-identical to it. The new corpus-builder guard is therefore retained: it requires both the November 2026 consolidation header and distinctive Second Amendment text markers before labelling an extracted text as current.
