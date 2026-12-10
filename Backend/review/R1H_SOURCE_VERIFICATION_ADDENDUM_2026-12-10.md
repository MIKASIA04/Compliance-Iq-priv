# R1h source-verification addendum — 10 December 2026

## Scope and disposition

This addendum is based on the 71-row `complianceiq-anchor-audit` artifact from workflow run `48506386575`, generated against commit `7461592e28c77c4ad0baa720a7477d85ab994a67`.

The companion `R1H_71_ROW_SOURCE_VERIFICATION.csv` preserves all original audit columns and adds source candidates, statutory section/paragraph, source-verification status, commencement status, and a row-level correction/review instruction.

**This is a source-verification and correction ledger, not a legal opinion or a claim that all 71 rows passed human legal review.** Automated exact-match and overlap statuses are preserved as originally emitted; they are not overwritten by desk verification.

## Audit inventory

- KYC: 40 rows (20 legacy/current pairs)
- PMLA: 15 rows
- DPDP: 16 rows
- Total: 71 rows

## KYC — entity scope is the blocking data-quality issue

The audit's questions do not identify an institution type, while the expected source label is generic (`rbi_kyc_2016` / `rbi_kyc_2025`). RBI has separate 2025 KYC directions for each regulated-entity class. The current-version anchors therefore cannot be assigned a unique applicable document until the question/test case supplies an entity type or the test is expanded into entity-specific variants.

Candidate RBI source documents:

| Entity | Document ID | RBI source |
|---|---|---|
| Commercial Banks | `rbi_kyc_commercial_banks_2025` | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141 |
| Small Finance Banks | `rbi_kyc_sfb_2025` | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13109 |
| Payments Banks | `rbi_kyc_payments_banks_2025` | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090 |
| Local Area Banks | `rbi_kyc_lab_2025` | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13064 |
| Regional Rural Banks | `rbi_kyc_rrb_2025` | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13040 |
| All India Financial Institutions | `rbi_kyc_aifi_2025` | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12969 |
| Urban Co-operative Banks | `rbi_kyc_ucb_2025` | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014 |
| Rural Co-operative Banks | `rbi_kyc_rcb_2025` | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12988 |
| NBFCs | `rbi_kyc_nbfc_2025` | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12943 |

RBI's Commercial Banks, SFB and LAB KYC pages were surfaced as updated as of 27 November 2026. Do not copy that update date to the other six documents without checking their current RBI pages. The current 2016 KYC document is a historical comparator, not a universal current source. For each K01–K20 current anchor, capture the exact paragraph from the applicable current document and its amendment history.

Row-level guidance:
- K01: current V-CIP anchor needs exact paragraph extraction; the audit's current candidate was not found by the chunk matcher.
- K02–K04: beneficial-owner definitions and thresholds must be checked in the chosen entity's instrument.
- K05: PEP relationship option is conditional; include the additional due-diligence safeguards in the answer/anchor context.
- K06–K07: current Principal Officer / Designated Director definitions were not found by exact chunk matching; record exact current paragraph.
- K08: phrase the prohibition as no correspondent relationship with a shell bank; do not generalise it to every kind of relationship.
- K09/K20: distinguish low-risk 10-year, medium-risk 8-year and high-risk 2-year periodic updation.
- K10–K19: source text may be present even where the automated chunk match failed; verify exact current paragraph and entity applicability rather than treating not-found as a legal failure.
- K16: the current Commercial Banks direction refers to small accounts in paragraph 28; the legacy paragraph 23 is not a safe current reference.

## PMLA — section map and corrections

Use the current amended Act text as the baseline: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00035_200315_1517807326550&filename=a2003-15.pdf&type=actfile

| ID | Section | Required treatment |
|---|---|---|
| P01 | 3 | Use amended definition, including concealment, possession, acquisition/use and projecting/claiming as untainted; preserve the continuing-activity explanation where relevant. |
| P02 | 12(1)(a) | Transaction records must enable reconstruction of individual transactions. |
| P03 | 12(3), separately 12(4) | Transaction records: five years from transaction date. Identity/account/business records: five years after relationship ends or account closes, whichever is later. Do not conflate the clocks. |
| P04 | 24 | **Unresolved version/commencement conflict.** The audit anchor reflects the 2013 presumption text. A 2023 Gazette amendment text appears to substitute Section 24 with a materially different burden rule, while the current consolidated section text and later judicial materials still quote the 2013 wording. Do not mark P04 verified until the amendment's commencement and operative consolidated text are confirmed from official Gazette/India Code records. |
| P05 | 6(1) | Central Government appoints the Adjudicating Authority by notification. |
| P06 | 16(1) | Existing anchor is only a location fragment. Include the trigger: material in possession and recorded reasons to believe an offence under Section 3 has been committed, plus the assigned-area/authorisation and place conditions. |
| P07 | 17(1)(a) | Search power; retain authorised-officer and reason-to-suspect context. |
| P08 | 19(1) | Reason to believe, recorded in writing, that the person has been guilty of an offence punishable under the Act. |
| P09 | 45(1) | State the twin bail conditions with statutory exceptions/provisos; avoid an unqualified summary. |
| P10 | 70(1)–(2) | Include company-officer responsibility and statutory defences/knowledge/consent/connivance/neglect qualifications. |
| P11 | 5(1), third proviso | 180 days from order; exclude High Court stay period and count a further period not exceeding 30 days from vacation of stay. |
| P12 | 11(1) | Civil-court powers include discovery/inspection, attendance/examination, production of records, affidavits and commissions. |
| P13 | 11A(1)(a) | Identity verification of clients and beneficial owners; do not map this solely to Section 12. |
| P14 | 4 and proviso | General 3–7 years plus fine; preserve the statutory exception allowing up to 10 years for specified scheduled offences. |
| P15 | 43(1) | Central Government, consulting the High Court Chief Justice, designates one or more Courts of Session as Special Courts by notification. |

Important: P04 is the only PMLA row deliberately left unresolved in this ledger pending primary-source commencement reconciliation. P06 requires a corrected anchor. The other entries are source-text checked at section level, with the qualifications above retained.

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

RBI issued separate 2026 Fraud Risk Management Directions on 31 July 2026 for the following categories. The NBFC instrument's applicability is limited to its defined applicable NBFC classes; it must not be treated as every NBFC without checking its scope.

| Entity | RBI notification ID | Official source |
|---|---:|---|
| Commercial Banks | 13641 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13641 |
| Small Finance Banks | 13632 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13632 |
| Payments Banks | 13623 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13623 |
| Local Area Banks | 13607 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13607 |
| Regional Rural Banks | 13599 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13599 |
| All India Financial Institutions | 13596 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13596 |
| Urban Co-operative Banks | 13614 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13614 |
| Rural Co-operative Banks | 13602 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13602 |
| Applicable NBFCs | 13590 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13590 |

The existing runtime registry has only Commercial Bank, RRB and AIFI 2026 records. The six additional source records are therefore missing from the registry. However, **do not add a `SUPERSEDES` edge merely because a 2026 direction exists**: check each new instrument's applicability and express repeal/supersession clause against the 2024 instrument first. This addendum does not silently infer those relationships. NBFC applicability must preserve the Upper Layer, Middle Layer and Base Layer (asset-size threshold) limits in the 2026 instrument.

## What can be reported as complete

- The 71-row artifact has been inspected and a row-level correction/provenance ledger prepared.
- PMLA P11's 180-day rule and its stay-period qualification are confirmed.
- PMLA P03 retention periods are separated correctly.
- DPDP statutory text and staged commencement dates are mapped.
- All nine RBI 2026 fraud-direction source documents are identified.

## Remaining closure gates

1. Add institution type to KYC evaluation questions or create entity-specific variants; then fill exact paragraph, update date and provenance for each current KYC anchor.
2. Resolve PMLA P04 against the official Gazette commencement and operative consolidated text.
3. Correct PMLA P06 anchor wording.
4. Add the six missing 2026 fraud source records to the registry after review; only add succession edges supported by each instrument's express repeal/supersession language.
5. Record source-file hashes and retrieval timestamps for every instrument; current registry metadata still has pending hashes/timestamps.
6. Have a qualified human reviewer sign off on legal interpretation. Automated retrieval and this desk-level source check are not that sign-off.

## Safety / reproducibility boundary

This addendum does not require live Neo4j or ChromaDB access, IFCB-10K changes, retraining, or modification of frozen model/SHAP artifacts. Keep those untouched.
