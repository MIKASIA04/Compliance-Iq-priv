# R1h source-verification addendum — 10 December 2026

## Scope and disposition

This addendum is based on the 71-row `complianceiq-anchor-audit` artifact from workflow run `48506386575`, generated against commit `7461592e28c77c4ad0baa720a7477d85ab994a67`.

The recovered companion artifact is the original `anchor_audit.csv` (71 rows, 16 original columns), now provided separately as `R1H_71_ROW_AUTOMATED_AUDIT.csv`. It preserves the workflow's automated statuses, matched excerpts, version provenance, and `human_semantic_validation` field. It does **not** contain the additional source-candidate, statutory paragraph, commencement, or row-level correction fields described in earlier draft wording; those details are documented in this addendum and the KYC matrix. The CSV has been recovered from the workflow artifact and is available as a conversation attachment; it is not committed to this branch.

**This is a source-verification and correction ledger, not a legal opinion or a claim that all 71 rows passed human legal review.** Automated exact-match and overlap statuses are preserved as originally emitted; they are not overwritten by desk verification.

## Audit inventory

- KYC: 40 rows (20 legacy/current pairs)
- PMLA: 15 rows
- DPDP: 16 rows
- Total: 71 rows

## KYC — entity scope is the blocking data-quality issue

The audit's questions do not identify an institution type, while the expected source label is generic (`rbi_kyc_2016` / `rbi_kyc_2025`). RBI has separate 2025 KYC Directions for each regulated-entity class. The current-version anchors therefore cannot be assigned a unique applicable document until the question/test case supplies an entity type or the test is expanded into entity-specific variants.

The nine candidate instruments are recorded in the companion 71-row CSV with their RBI source URLs. The RBI Master Directions index and each individual current direction are the source of truth. The current RBI pages now show different update dates by entity: Commercial Banks, SFBs, Payments Banks, LABs, RRBs and UCBs are updated as of 27 November 2026; Rural Co-operative Banks are updated as of 18 September 2026; AIFIs and NBFCs are updated as of 29 December 2025. The directions were issued on 28 November 2025 and their commencement clauses state that they take effect from the date of issue. Later amendment directions must still be tracked separately; an updated-as-of date is not itself the commencement date of each amendment. See the individual official sources in the table below.

Row-level guidance:
- K01: current V-CIP anchor needs exact paragraph extraction from the selected entity's current direction; the audit's current candidate was not found by the chunk matcher.
- K02–K04: beneficial-owner definitions and thresholds must be checked in the chosen entity's instrument.
- K05: PEP relationship option is conditional; include the additional due-diligence safeguards in the answer/anchor context.
- K06–K07: current Principal Officer / Designated Director definitions need exact paragraph extraction.
- K08: phrase the prohibition as no correspondent relationship with a shell bank; do not generalise it to every kind of relationship.
- K09/K20: distinguish low-risk 10-year, medium-risk 8-year and high-risk 2-year periodic updation, and verify the relevant direction's exact provision.
- K10–K19: source text may be present even where the automated chunk match failed; verify exact current paragraph and entity applicability rather than treating not-found as a legal failure.
- K16: the current Commercial Banks direction's small-account paragraph should be checked against the current version rather than carrying forward the legacy paragraph number.

**Closure blocker:** the audit question set needs an explicit entity type. Without it, no unique current KYC source/version can be assigned. A broad “all entities” claim would require entity-specific variants and source checks for every category.

## PMLA — section map and corrections

Use the current amended Act text as the baseline: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00035_200315_1517807326550&filename=a2003-15.pdf&type=actfile

| ID | Section | Required treatment |
|---|---|---|
| P01 | 3 | Use amended definition, including concealment, possession, acquisition/use and projecting/claiming as untainted; preserve the continuing-activity explanation where relevant. |
| P02 | 12(1)(a) | Transaction records must enable reconstruction of individual transactions. |
| P03 | 12(3), separately 12(4) | Transaction records: five years from transaction date. Identity/account/business records: five years after relationship ends or account closes, whichever is later. Do not conflate the clocks. |
| P04 | 24 | **Corrected: current operative text is the 2013 substituted wording.** The apparent later replacement was a proposal/bill text, not an enacted and commenced amendment to Section 24. The current India Code consolidated text and section amendment history identify the operative Section 24 wording as substituted by Act 2 of 2013, effective 15 February 2013. Retain the current wording: in proceedings relating to proceeds of crime, (a) for a person charged under Section 3, the Authority/Court shall presume proceeds are involved unless the contrary is proved; and (b) for any other person, the Authority/Court may presume the same. Keep the 2013 scope and subsection distinction in the answer; do not use the older pre-2013 wording. |
| P05 | 6(1) | Central Government appoints the Adjudicating Authority by notification. |
| P06 | 16(1) | **Anchor corrected in question generator.** Include material in possession, recorded reasons to believe an offence under Section 3 has been committed, entry only within the assigned area or with authorisation from the authority assigned that area, and the place/activity conditions. Survey powers also include inspection of records, verification of proceeds/transactions and requiring relevant information. |
| P07 | 17(1)(a) | Search power; retain authorised-officer and reason-to-suspect context. |
| P08 | 19(1) | Reason to believe, recorded in writing, that the person has been guilty of an offence punishable under the Act. |
| P09 | 45(1) | State the twin bail conditions with statutory exceptions/provisos; avoid an unqualified summary. |
| P10 | 70(1)–(2) | Include company-officer responsibility and statutory defences/knowledge/consent/connivance/neglect qualifications. |
| P11 | 5(1), third proviso | 180 days from order; exclude High Court stay period and count a further period not exceeding 30 days from vacation of stay. |
| P12 | 11(1) | Civil-court powers include discovery/inspection, attendance/examination, production of records, affidavits and commissions. |
| P13 | 11A(1)(a) | Identity verification of clients and beneficial owners; do not map this solely to Section 12. |
| P14 | 4 and proviso | General 3–7 years plus fine; preserve the statutory exception allowing up to 10 years for specified scheduled offences. |
| P15 | 43(1) | Central Government, consulting the High Court Chief Justice, designates one or more Courts of Session as Special Courts by notification. |

Important: P04's statutory wording conflict is resolved at source-text level as described above; human legal sign-off remains pending. P06's question anchor has been strengthened, but its full Section 16(1) conditions still require a complete-context review. Other entries are source-text checked at section level, with the qualifications above retained.

## DPDP — textual matches are not current operative obligations

Act: https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf

Commencement notification G.S.R. 843(E), 13 November 2025: https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf

The notification stages commencement:
- Section 2 definitions and the provisions listed in clause (a) commenced on 13 November 2025.
- Section 6(9) and Section 27(1)(d) commenced on 13 November 2026.
- Sections 3–5, Sections 6(1)–(8) and (10), Sections 7–17, and the other provisions listed in clause (c) are scheduled 18 months after publication: 13 May 2027.

Row map:
- D01–D04: Section 2(i), 2(j), 2(t), 2(u) respectively; definitions effective 13 November 2025.
- D05: Section 5; scheduled 13 May 2027.
- D06: Section 7(a); scheduled 13 May 2027.
- D07: Section 9(3); scheduled 13 May 2027.
- D08: Section 9(1); scheduled 13 May 2027.
- D09: Section 2(g); definition effective 13 November 2025.
- D10: Section 2(z); definition effective 13 November 2025.
- D11: Section 2(l) definition effective 13 November 2025; SDF appointment duty under Section 10(2)(a) scheduled 13 May 2027.
- D12: Section 14; scheduled 13 May 2027.
- D13: Section 12; scheduled 13 May 2027.
- D14: Section 8(5); scheduled 13 May 2027.
- D15: Section 3(b); scheduled 13 May 2027.
- D16: Schedule penalty entry for Section 8(5), maximum ₹250 crore; not operative as of 10 December 2026, scheduled with Section 8(5) for 13 May 2027.

The audit may say the statutory text matches. It must not say that the not-yet-commenced substantive duties/penalties were already enforceable on the evaluation date.

## Fraud Risk Management Directions — 2026 source coverage

The six additional 2026 instrument records are now present in the offline registry and their primary RBI notification pages have been independently checked for title, date, reference number and entity applicability. Each direction states that it takes effect immediately upon issuance (31 July 2026).

| Entity category | Registry ID | RBI reference | Notification ID | Source |
|---|---|---|---:|---|
| Small Finance Banks | `rbi_fraud_sfb_2026` | RBI/DoS/2026-27/421 | 13632 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13632 |
| Payments Banks | `rbi_fraud_payments_banks_2026` | RBI/DoS/2026-27/430 | 13623 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13623 |
| Local Area Banks | `rbi_fraud_lab_2026` | RBI/DoS/2026-27/446 | 13607 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13607 |
| Urban Co-operative Banks | `rbi_fraud_ucb_2026` | RBI/DoS/2026-27/439 | 13614 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13614 |
| Rural Co-operative Banks | `rbi_fraud_rcb_2026` | RBI/DoS/2026-27/451 | 13602 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13602 |
| Non-Banking Financial Companies | `rbi_fraud_nbfc_2026` | RBI/DoS/2026-27/463 | 13590 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13590 |

The 2026 NBFC Direction applies to applicable NBFCs in the Upper Layer and Middle Layer, and Base Layer NBFCs with asset size ₹500 crore and above (including HFCs wherever applicable). The registry's NBFC note must preserve this limitation; it must not imply universal applicability to every NBFC.

The six 2026 instruments contain entity-specific repeal-and-saving provisions. For example, the Payments Banks direction repeals existing fraud-risk directions/instructions/guidelines applicable to Payments Banks, and the Local Area Banks direction does likewise for LABs. This establishes repeal of the applicable legacy instrument set for those entity classes. It does **not** establish that the 2024 Commercial Banks/RRBs/AIFIs instrument was their predecessor. Therefore, no cross-entity `SUPERSEDES` edges have been added for these six instruments. The three existing 2024 succession edges remain restricted to Commercial Banks, RRBs and AIFIs, subject to the original source evidence recorded for those records.

The new records' source URLs, titles, publication/effective dates and reference numbers are recorded. Source-file SHA-256 hashes and retrieval timestamps are still pending; paragraph-level source extraction and full legacy circular mapping are not yet complete. The automated resolver can now identify the six entity-specific 2026 instruments, but this alone does not complete the full succession graph.

## What can be reported as complete

- The 71-row artifact has been inspected and a row-level correction/provenance ledger prepared; the ledger explicitly retains unresolved items.
- PMLA P11's 180-day rule and its stay-period qualification are confirmed.
- PMLA P03 retention periods are separated correctly.
- DPDP statutory text and staged commencement dates are mapped.
- All nine entity-specific 2026 fraud-direction records are represented in the offline registry. The six additional records have been source-checked for title/reference/date/entity scope; full source-file hashes, retrieval timestamps, paragraph-level extraction and predecessor mapping remain pending. Existing succession edges remain limited to the three original entity categories.

## Remaining closure gates

1. Convert the 180 candidate KYC pairs into verified entity-specific evaluations by checking exact paragraphs, scope/exclusions, current dates and source provenance; do not score the pairs before this is done.
2. Expand P06's anchor/context to capture all Section 16(1) conditions and inspect the complete section in the source chunk; retain human review status.
3. Complete paragraph-level source extraction and full legacy circular/predecessor mapping for all nine fraud directions before adding any further succession edges.
4. Record source-file SHA-256 hashes and retrieval timestamps for every instrument; registry metadata still has pending hashes/timestamps.
5. Have a qualified human reviewer sign off on legal interpretation and gold-anchor semantic validity. Automated retrieval and desk-level source checking are not that sign-off.

## Safety / reproducibility boundary

This addendum does not require live Neo4j or ChromaDB access, IFCB-10K changes, retraining, or modification of frozen model/SHAP artifacts. Keep those untouched.


## KYC entity-scope matrix — 10 December 2026

A machine-readable candidate matrix has been added at `Backend/data/eval/kyc_entity_applicability_matrix.json`.

- Preserves the original 20 unique KYC baseline questions.
- Maps each baseline question against the nine candidate entity-specific 2025 KYC instruments (180 candidate entity-question pairs).
- All 180 pairs are explicitly marked `not_scored_pending_entity_source_paragraph_validation`; none is presented as verified or scored.
- This is an applicability-review worklist, not a claim that 180 independent questions have been validated. Final question counts must report 20 unique baseline concepts separately from the entity-question pairs.
- Each pair still requires checking the instrument's exact paragraph, scope, any exclusions, and whether the provision is materially equivalent across entity types.

The matrix removes the ambiguity about which instrument each entity-question pair is intended to be checked against. It does not itself prove applicability or legal equivalence. The official RBI Master Directions index and the individual linked instrument text remain the source of truth.

## PMLA P04/P06 corrections — 10 December 2026

P04 has been resolved at source-text level: the current India Code section text and amendment history show the operative Section 24 wording as substituted by Act 2 of 2013 with effect from 15 February 2013. The later text that triggered the earlier concern was not a commenced amendment to the Act. The question anchor now includes the charged-under-Section-3 condition and should be reviewed against the complete section, including clause (b) for any other person.

P06's anchor was expanded to include the material-in-possession and recorded-reasons-to-believe trigger under Section 16(1), rather than matching only the location fragment. The full section still needs human semantic/legal review before any gold-anchor sign-off.


## Latest CI result — 10 December 2026

For commit `8a2ee818c2469b860929b5cd838cb6718684906e`, both configured pull-request workflows completed successfully: API request validation (run `48581929038`) and automated regulatory anchor audit (run `48581928902`). This confirms the configured CI checks only; it is not a substitute for human legal/semantic validation.

The recovered original 71-row workflow CSV was inspected and contains 71 records with the 16 original audit fields. It does not contain the separately described enrichment columns; the source candidates, section/paragraph mapping, commencement status and correction guidance are documented in this addendum instead. P04 records the operative Section 24 wording; P06 remains flagged for complete-context review. The original CSV is available as a separate conversation attachment and is not committed into this branch.


### Current entity-specific KYC instrument metadata

| Entity | RBI reference | Instrument ID | Current page update date | Official source |
|---|---|---|---|---|
| Commercial Banks | RBI/DOR/2025-26/169 | 13141 | 27 Nov 2026 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141 |
| Small Finance Banks | RBI/DOR/2025-26/200 | 13109 | 27 Nov 2026 | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13109 |
| Payments Banks | RBI/DOR/2025-26/218 | 13090 | 27 Nov 2026 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090 |
| Local Area Banks | RBI/DOR/2025-26/243 | 13064 | 27 Nov 2026 | https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13064 |
| Regional Rural Banks | RBI/DOR/2025-26/266 | 13040 | 27 Nov 2026 | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13040 |
| All India Financial Institutions | RBI/DOR/2025-26/335 | 12969 | 29 Dec 2025 | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12969 |
| Urban Co-operative Banks | RBI/DOR/2025-26/291 | 13014 | 27 Nov 2026 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014 |
| Rural Co-operative Banks | RBI/DOR/2025-26/316 | 12988 | 18 Sep 2026 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12988 |
| Non-Banking Financial Companies | RBI/DOR/2025-26/361 | 12943 | 29 Dec 2025 | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12943 |

RBI's 29 December 2025 CKYCR clarification amendments are separate instruments, and the November 2026 amendments for specific categories are separately reflected in current page update history. The matrix therefore stores the master-direction ID and current consolidated update date, not a single universal update date for all entities. Exact paragraph-by-paragraph KYC anchor equivalence is still pending; do not score the 180 candidate pairs as validated.

## CI refresh — latest PR head, 10 December 2026

The latest PR head at `6aefb7f3b336a7f4a505e0680e6d450ee62cffb0` has now been checked directly. Both configured pull-request workflows completed successfully:
- Automated regulatory anchor audit — run `48582604082`.
- API request validation tests — run `48582603961`.

This supersedes the earlier CI note naming `8a2ee818c2469b860929b5cd838cb6718684906e` as the latest verified commit. These workflow successes confirm the configured automated checks and artifact generation only; they do not constitute human legal/semantic sign-off, live retrieval evaluation, or validation of all source paragraphs.


## Adwita follow-up: 71-row verification ledger and corpus entity scope — 10 December 2026

The original source-verification ledger supplied by Adwita is now committed at `Backend/review/R1H_71_ROW_SOURCE_VERIFICATION.csv` (71 records, 23 data columns; the synthetic display index column was omitted). It is distinct from the original 16-column automated workflow audit. The ledger retains the source-verification fields and records P06 with a corrected Section 16(1) trigger anchor. For P06, stale automated match fields and the unrelated prior chunk excerpt were cleared; the corrected anchor is marked `NOT_RECOMPUTED_AFTER_ANCHOR_CORRECTION`. It is not represented as a successful corpus match or as human-validated.

### KYC corpus finding

A direct inspection of the checked-in `Backend/data/chunks.json` shows 69 chunks under the single source label `Rbi Kyc Master Direction`. The first chunk identifies that source as the **Master Direction – Know Your Customer (KYC) Direction, 2016**, RBI/DBR/2015-16/18, updated as on 14 August 2025. This is the 2016 consolidated Master Direction and is not an identifiable 2025 entity-specific KYC Direction. No separate 2025 KYC source ID for Commercial Banks, SFBs, Payments Banks, LABs, RRBs, AIFIs, UCBs, RCBs or NBFCs appears in the checked-in chunks.

Therefore, the evidence does **not** support saying that any entity's 2025 Direction is currently in the corpus. Although the current KYC anchors use wording associated with Commercial Banks and the source may be a generic/broad RBI KYC direction, the current corpus cannot establish that it contains the 2025 Commercial Banks instrument. The nine entity-specific 2025 directions remain candidate source mappings only until the actual PDF/text is indexed and source provenance is verified.

The ledger has 12 of 20 current KYC anchors classified as `ANCHOR_NOT_FOUND` in the original audit. That count is a phrase-audit result against the currently indexed corpus; it does not prove the provisions are absent from all entity-specific 2025 instruments. The other eight current anchors are not thereby validated: several are version-ambiguous and the KYC source label is generic. All 20 current KYC anchors still need explicit institution scope and exact paragraph/source verification. The 180-pair, nine-entity applicability matrix remains an unscored worklist.

No Neo4j, ChromaDB, IFCB-10K, frozen model or SHAP artifact was accessed or changed for this correction.


## Correction: official Commercial Banks KYC 2025 source verified — 10 December 2026

The earlier statement that no 2025 Commercial Banks KYC Direction could be identified was incorrect. The official RBI page is https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141 and identifies **Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025**, RBI/DOR/2025-26/169, dated 28 November 2025 and updated as on 29 December 2025. RBI's 28 November 2025 circular explicitly replaces references to the 2016 Master Direction in the specified payment-system instructions with this 2025 Commercial Banks instrument.

A source/paragraph desk review was completed for all 20 current KYC anchors against the official Commercial Banks 2025 page. All 20 anchor texts were located in the official source, with paragraph mapping recorded in the CSV. Key mappings include beneficial-owner definitions at Chapter I, C.5(1)(iv)(a)–(c); V-CIP at C.5(1)(xvi); PEP accounts at paragraph 45; marketing-firm monitoring at paragraph 41(2); periodic KYC at paragraph 42(1); and third-party CDD responsibility at paragraph 22(5).

**Scope limitation:** paragraph 3 applies the instrument to Commercial Banks, defining the class to exclude Small Finance Banks, Payment Banks and Local Area Banks. These 20 matches therefore validate the Commercial Banks source only; they do not validate the 180 candidate concept/entity pairs across all nine institution classes. Paragraph 1(2) says the instrument takes effect on the day it is placed on RBI's official website; the instrument is dated 28 November 2025. A publication timestamp should be checked before encoding a more granular effective date.

**Corpus limitation:** the checked-in Backend/data/chunks.json still contains 69 KYC chunks labelled Rbi Kyc Master Direction, identifying the 2016 direction updated through 14 August 2025. The 2025 Commercial Banks instrument has not yet been ingested into the retrieval corpus. Therefore the ledger's earlier ANCHOR_NOT_FOUND statuses describe absence from the old indexed corpus, not absence from the official 2025 source. The CSV now records official-source matches and paragraph references while keeping qualified human legal sign-off pending. No Neo4j, ChromaDB, IFCB-10K, frozen model or SHAP artifact was accessed or changed.


## Current-version correction and re-review boundary — 10 December 2026

The official RBI Commercial Banks KYC page now identifies the consolidated Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 as **updated as on 27 November 2026**, not 29 December 2025. The 2025 base instrument is RBI/DOR/2025-26/169, dated 28 November 2025. The current page is https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141.

The amendment chain must be included in source validation:

- 29 December 2025: RBI/2025-26/166, DOR.AML.REC.370/14.01.002/2025-26; immediate effect; inserts an explanation in paragraph 65 about the responsibility of the RE that last uploaded/updated CKYCR records and the continuing CDD responsibility of a bank relying on downloaded records.
- 18 September 2026: RBI/2026-27/257, DOR.AML.REC.226/14.01.002/2026-27; immediate effect; extends the certified-copy provision to Foreign Portfolio Investors.
- 27 November 2026: RBI/2026-27/311, DoR.AML.REC.No.263/14-01-001/2026-27; inserts money-mule / highly suspicious account definitions and a time-bound SOP. Its commencement is 1 July 2027 or an earlier date chosen by a bank.

The earlier ledger update overstated the maturity of the 20-row desk review. The current consolidated page and amendments are now identified, but each exact anchor-to-paragraph mapping still needs a full-text recheck against the consolidated current instrument and relevant amendments. Accordingly, all 20 current KYC rows have been downgraded to `OFFICIAL_SOURCE_CANDIDATE_MATCH_PENDING_FULL_PARAGRAPH_AUDIT`; their paragraph mappings are preliminary, not legal validation. The earlier assertion that all 20 were fully source/paragraph verified should not be relied on.

The consolidated instrument's paragraph 3 limits its applicability to Commercial Banks and excludes Small Finance Banks, Payment Banks and Local Area Banks. The other entity-specific instruments need their own version/amendment checks. The 69 KYC chunks in the checked-in corpus still represent the 2016 Master Direction; the 2025 source has not been ingested into the retrieval corpus. No Neo4j, ChromaDB, IFCB-10K, frozen model or SHAP artifact was accessed or changed.


## Author decision and current KYC/R1e disposition — 10 December 2026 (authoritative correction)

Adwita has confirmed the intended source scope and evaluation treatment:

- Validate the 20 current KYC anchors **only against the Commercial Banks – Know Your Customer Directions, 2025**. This is a Commercial Banks-only source check, not an all-entity claim.
- Keep the 180 concept × entity pairs **not scored / future work**. No scores or validation claims are assigned to those pairs.
- Describe the work as **source-text verification by the authors**. Do not call it legal sign-off, legal certification, or qualified legal review.
- P04, P06 and the DPDP source checks are described as source-text checks by the authors, not legal sign-off.

### Current source and amendment chain

The official RBI consolidated page identifies RBI/DOR/2025-26/169, dated 28 November 2025, updated as on **27 November 2026**: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141

The relevant amendment chain is:
1. 29 December 2025, RBI/2025-26/166, DOR.AML.REC.370/14.01.002/2025-26 — immediate effect; adds the paragraph 65 CKYCR explanation on the last uploading/updating RE's identity/address verification responsibility and the relying bank's continuing CDD responsibility. Official consolidated source and amendment footnotes: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141
2. 18 September 2026, RBI/2026-27/257, DOR.AML.REC.226/14.01.002/2026-27 — immediate effect; extends the certified-copy alternative to Foreign Portfolio Investors. Official consolidated source and amendment footnotes: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141
3. 27 November 2026, RBI/2026-27/311, DoR.AML.REC.No.263/14-01-001/2026-27 — inserts debit-hold, highly suspicious account and money-mule definitions and a time-bound SOP; effective 1 July 2027 or earlier date chosen by a bank. Official notice: https://www.rbi.org.in/scripts/notificationuser.aspx/upload/notification/upload/NotificationUser.aspx?Id=13763&Mode=0

Paragraph 3 of the consolidated Directions defines the scope as Commercial Banks and expressly excludes Small Finance Banks, Payment Banks and Local Area Banks. The 20-anchor check must therefore not be generalized to the other eight entity classes.

### Evidence and completion boundary

The official current instrument and all three amendments are now identified. However, the complete consolidated text could not be reliably extracted in this run for a line-by-line recheck of every one of the 20 candidate paragraph mappings. The CSV's paragraph references remain **candidate mappings pending full paragraph/context recheck**, not a completed 20/20 source-text verification. Do not claim 20/20 verified until that exact text comparison is recorded.

The checked-in `Backend/data/chunks.json` still contains the 2016 Master Direction KYC material, not the 2025 Commercial Banks Directions. The existing R1e Flat-vs-Graph table is author-supplied and its "current version" comparison cannot be represented as current Commercial Banks 2025 KYC retrieval evidence. No safe, reproducible 51-question raw KYC slice was available in the branch to rerun against a separately prepared 2025 corpus; no live Neo4j or ChromaDB access is permitted. Accordingly, report the KYC current-version retrieval comparison as **not rerun against the 2025 Commercial Banks Directions** and state this explicitly as a limitation in manuscript Section 5.3. Do not silently reuse the old 2016-index result.

No 2025 source was inserted into the live corpus, and no Neo4j, ChromaDB, IFCB-10K, frozen model or SHAP artifact was accessed or changed. The 180-pair matrix remains **not scored / future work**.


## Targeted paragraph checks against RBI's official page text — 10 December 2026

The official RBI page was opened and its visible text was checked for the following specific anchors. This is a targeted text check, not a complete 20-row validation:

- **K01 V-CIP:** Chapter I, C.5(2)(xvi), not C.5(1)(xvi). The current page defines V-CIP under the second definitions group and includes the process description immediately after the definition.
- **K07 Designated Director:** paragraph 14, not C.5(1)(vii). Paragraph 14(1) defines the Board-nominated person and 14(3) states the Principal Officer must not be nominated as Designated Director.
- **K08 shell-bank correspondent prohibition:** paragraph 73(7) states that the bank shall not enter into or continue a correspondent relationship with a shell bank; paragraph 73(8) separately addresses respondent banks' accounts not being used by shell banks. Preserve this narrow correspondent-relationship context.
- **K17 batch transfer:** Chapter I, C.5(2)(xvii)(a), where batch transfer is defined in the wire-transfer definitions.
- **K19 third-party CDD:** paragraph 22(5) states that the bank retains ultimate responsibility for CDD and applicable enhanced due diligence.

The official RBI page text retrieved during this check displayed a December 29, 2025 version header in one cached page view, while RBI search results and the official current page record identify the consolidated version as updated November 27, 2026. The latter current-version designation and amendment history are used for the version boundary; the exact paragraph checks above should be repeated against the full downloadable consolidated November 27, 2026 text before closing all 20 rows. The current 2026 amendments do not justify silently changing the anchor mappings above; the September 18, 2026 amendment does change paragraph 5(1)(v) to include FPIs, and the November 27, 2026 amendment adds the money-mule/debit-hold SOP with commencement July 1, 2027 or earlier bank implementation.

Official source links:
- Consolidated Commercial Banks Directions: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- 29 December 2025 amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13242&Mode=0
- 18 September 2026 amendment: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0
- 27 November 2026 Second Amendment: https://www.rbi.org.in/scripts/notificationuser.aspx?Id=13763&Mode=0

These checks are recorded as source-text verification by the authors. They are not legal sign-off.


## Primary-source paragraph evidence ledger update — 11 December 2026

The official RBI consolidated page directly confirms the title **Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025 (Updated as on November 27, 2026)**, RBI/DOR/2025-26/169, DOR.AML.REC.No.88/14.01.002/2025-26: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141. Paragraph 3 limits this source to Commercial Banks and excludes Small Finance Banks, Payment Banks and Local Area Banks.

The 20 current KYC ledger rows now contain mapped paragraph references and concise supporting context excerpts from the official RBI page. Definitions and operative provisions are separated where needed (V-CIP definition/process; Designated Director definition/designation; shell-bank definition/correspondent restrictions; CKYCR definition/paragraph 65; UCIC paragraphs 70–71). This is source-location evidence for author review, not legal or semantic adjudication.

The official amendment chain is reconciled at the instrument level:
- 29 December 2025, RBI/2025-26/166: inserts the CKYCR Explanation after paragraph 65(10), addressing the last uploader/updater's identity/address verification and the relying bank's continuing CDD responsibility. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13242&Mode=0
- 18 September 2026, RBI/2026-27/257: extends the certified-copy alternative in paragraph 5(1)(v) to FPIs, immediate effect. https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0
- 27 November 2026, RBI/2026-27/311: inserts debit-hold, highly suspicious account and money-mule definitions/SOP, effective 1 July 2027 or earlier bank-selected implementation. https://rbi.org.in/scripts/notificationuser.aspx?Id=13763&Mode=0

The CSV status is now **BASE_RBI_TEXT_AND_AMENDMENT_SCOPE_RECONCILED; FINAL_AUTHOR_CONTEXT_REVIEW_PENDING**. This means the consolidated source version and amendment chain are identified and candidate paragraph/context excerpts are recorded. It does not mean 20/20 legal/semantic validation or an exhaustive inventory of the new 27 November 2026 provisions. P04/P06 and DPDP remain described as source-text verification by the authors, never legal sign-off. The 180 concept × entity pairs remain **not scored / future work**.

The checked-in `Backend/data/chunks.json` remains 140 chunks, including 69 chunks of the 2016 KYC Master Direction. No 2025 source was ingested into the live corpus and no R1e live retrieval evaluation was run. No Neo4j, ChromaDB, IFCB-10K, frozen model or SHAP artifact was accessed or changed.


## RBI page-version discrepancy — 11 December 2026 (supersedes conflicting version statements above)

A fresh check found a material discrepancy that must remain explicit. RBI's Master Directions index/search listing identifies the Commercial Banks KYC Directions as updated 27 November 2026. However, directly opening the canonical `id=13141` page in the current web retrieval returned a page header updated as on 29 December 2025. The RBI previous-version archive also lists a September 18, 2026 edition. The November 27, 2026 Second Amendment notice itself is available and confirms its operative text and commencement (1 July 2027 or earlier bank-selected date), but the direct consolidated HTML/PDF bytes for the November 27 consolidated edition have not yet been independently retrieved in this pass.

Therefore: cite the RBI index record and official amendment notices; do not say the November 27 consolidated full text was independently downloaded or line-by-line compared. The 20 ledger mappings and excerpts are mapped to the official December 29, 2025 page text with the amendment chain recorded separately. The 18 September 2026 amendment changes paragraph 5(1)(v), and the November 27 Second Amendment inserts definitions and SOP provisions; neither is to be silently treated as fully integrated into the retrieved December 29 page. Final author context review against the actual latest consolidated file remains open.

Official evidence: RBI index listing https://www.rbi.org.in/ScriptS/BS_ViewMasterDirections.aspx; canonical KYC page https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141; September 18 amendment https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13699&Mode=0; November 27 Second Amendment https://www.rbi.org.in/scripts/notificationuser.aspx/upload/notification/upload/NotificationUser.aspx?Id=13763&Mode=0. The 29 December 2025 CKYCR amendment remains https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13242&Mode=0.
