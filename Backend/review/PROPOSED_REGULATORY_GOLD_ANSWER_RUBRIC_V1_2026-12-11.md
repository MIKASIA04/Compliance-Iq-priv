# Proposed Regulatory Gold-Answer Rubric v1

**Date:** 11 December 2026  
**Status:** Draft for reviewer/author/legal validation. Not wired into the benchmark.  
**Purpose:** Convert the offline source-location checks into explicit answer-completeness criteria for a future, versioned evaluation set. This file does not edit `make_questions.py`, `questions.json`, the existing gold answers, or any retrieval corpus.

## Scoring protocol

Score each answer on four dimensions, 0–2 each (maximum 8):
1. **Legal rule:** identifies the correct statutory/directional rule.
2. **Required elements:** includes all material elements listed below.
3. **Scope and exceptions:** preserves conditions, exceptions, exclusions and responsible entity.
4. **Temporal/version accuracy:** identifies the applicable edition and commencement/as-of date where relevant.

A phrase match alone earns no more than 1/2 for legal rule and 0 for completeness where required elements are missing. Do not award full credit for a correct section number paired with a materially incomplete rule. Mark legal ambiguity for human adjudication rather than guessing.

## A. Commercial Banks KYC — 20 proposed acceptance rubrics

Scope: RBI Commercial Banks KYC Directions 2025 only. Do not generalise these criteria to SFBs, Payments Banks, LABs, cooperative banks, RRBs, AIFIs or NBFCs. Source: RBI consolidated Commercial Banks KYC Directions, RBI/DOR/2025-26/169, dated 28 November 2025, current consolidated page updated 27 November 2026, plus separately applicable amendments.

| ID | Minimum answer elements for full credit | Common false-positive / omission |
|---|---|---|
| K01 | V-CIP is an alternative customer-identification method conducted by an authorised bank official; facial recognition; secure, live, informed-consent audio-visual interaction; independent verification and audit trail; distinguish definition from operational standards in paragraphs 26–27. | “Facial recognition” alone. |
| K02 | Company BO: natural person(s), acting alone/together or through one/more juridical persons, with ownership/entitlement threshold or control; where no such natural person is identified, senior managing official fallback as prescribed. | Stating only a shareholding threshold without control/fallback. |
| K03 | Partnership BO: natural person(s) with more than 10% capital/profits or control; where none identified, senior managing official fallback. | Confusing company threshold with partnership threshold. |
| K04 | Unincorporated association/body: natural person(s) with more than 15% property/capital/profits or control; fallback where no natural person identified. | Using 10% threshold or omitting control. |
| K05 | PEP relationship is optional for bank; senior-management approval, source of wealth/funds, enhanced ongoing monitoring and risk management controls apply when establishing/continuing relationship. | “PEPs may open accounts” without conditions. |
| K06 | Principal Officer is bank-nominated management-level officer responsible for furnishing information under Rule 8; distinguish definition from paragraph 15 responsibilities/notifications. | Confusing Principal Officer with Designated Director. |
| K07 | Designated Director definition: MD/whole-time Director duly authorised by Board; distinguish Chapter X paragraph 14 designation, Board nomination and FIU-IND notification rules. | Citing paragraph 14 as the definition. |
| K08 | Bank must not enter into or continue a correspondent relationship with a shell bank; separately, respondent-bank accounts must not be used by shell banks. | Broad “regulated entity” wording or conflating paragraphs 73(7) and 73(8). |
| K09 | Low-risk periodic KYC at least once every 10 years; include applicable temporary accommodation only when question supplies due-date context. | Treating temporary extension as universal or unconditional. |
| K10 | Closely monitor transactions in marketing-firm accounts, especially MLM companies; consider high-risk indicators and risk-based monitoring. | Treating every marketing company as automatically prohibited. |
| K11 | Non-face-to-face customer opens account without visiting bank branch/offices or meeting bank officials; distinguish definition from enhanced due diligence measures. | Only one of the two alternatives. |
| K12 | Walk-in customer has no account-based relationship with bank but undertakes transaction with it. | Omitting either element. |
| K13 | UCIC for new relationships with individual customers and existing individual customers; paragraph 71 option for walk-in/occasional customers is subject to identification of frequent customers and allotment. | Claiming UCIC required for every isolated walk-in transaction. |
| K14 | Correspondent banking is provision of banking services by one bank (correspondent) to another (respondent); examples/services should be included if asked. | Describing only payment transfer. |
| K15 | On receipt from CNO of a Section 12A freeze order, bank acts without delay; distinguish from separate bank-initiated prevention under paragraph 57(7). | Conflating receipt of order with bank's own suspicion-based action. |
| K16 | Small Account: Rule 9(5) reference plus operational limits—annual credits ₹1 lakh, monthly withdrawals/transfers ₹10,000, balance ₹50,000 subject to specified exception, and 12-month operation/conditional extension. | Giving only limits or only statutory cross-reference when asked “what are”. |
| K17 | Batch transfer: multiple individual cross-border wire transfers from a single originator bundled in a batch file for transmission to beneficiaries; retain all defining elements. | “Several wire transfers” without single-originator/batch-file conditions. |
| K18 | CKYCR receives, stores, safeguards and retrieves KYC records digitally; distinguish entity definition from bank upload/sharing obligations in paragraph 65. | Treating CKYCR as the bank's own database. |
| K19 | Third-party CDD reliance subject to obtaining records, immediate availability of copies, regulated/supervised third party and jurisdictional risk conditions; ultimate responsibility remains with bank. | Only saying bank retains ultimate responsibility. |
| K20 | High-risk customers: periodic KYC updation at least once every 2 years, measured from account opening/last KYC updation as prescribed. Mention medium-/low-risk intervals only as clearly labelled context, not as substitutes for the requested high-risk interval. | Giving the 8-year or 10-year interval as the high-risk rule, or omitting the reference point. |

## B. PMLA — 15 proposed acceptance rubrics

Primary source: Department of Revenue consolidated PMLA Act. The older India Code reproduction previously consulted is not reliable for every amended provision; use the consolidated source and amendment history.

| ID | Provision | Minimum answer elements for full credit |
|---|---|---|
| P01 | Section 3 | Attempt, knowingly assist, knowingly be party to, or actual involvement in process/activity connected with proceeds of crime; concealment, possession, acquisition, use, projecting/claiming as untainted; continuing-activity Explanation. |
| P02 | Section 12(1)(a)–(b) | Records sufficient to reconstruct individual transactions and furnish prescribed transaction information to Director; include attempted transactions where applicable Rules require. |
| P03 | Sections 12(3)–(4) | Distinguish five years from transaction date for transaction records from five years after business relationship ends/account closes (whichever later) for client identity/account files and correspondence. |
| P04 | Section 24 | Charged under Section 3: Authority/Court shall presume unless contrary proved; any other person: may presume. |
| P05 | Section 6 | Central Government appoints Adjudicating Authority by notification; composition includes Chairperson and two other Members with statutory qualifications. |
| P06 | Section 16 | Material in possession; recorded reasons to believe Section 3 offence; assigned area or authorisation; qualifying place/activity connection. |
| P07 | Section 17 | Authorised officer and recorded reasons; qualifying suspicion re proceeds/records/property; statutory preconditions, search/seizure powers, sealed transmission and 30-day retention application safeguard. |
| P08 | Section 19 | Specified authorised officer; material and written reason to believe person guilty; communicate grounds promptly; sealed transmission and production before Magistrate within 24 hours excluding journey time. |
| P09 | Section 45 | Public Prosecutor opportunity to oppose; if opposed, reasonable grounds on not guilty and not likely to commit offence; statutory proviso exceptions and controlling constitutional interpretation where relevant. |
| P10 | Section 70 | Company and persons in charge/responsible at time; lack-of-knowledge/due-diligence defence; officer-specific consent, connivance or neglect limb. |
| P11 | Section 5(1) | Provisional attachment up to 180 days; exclude High Court stay period; up to 30 days after vacation; distinguish adjudication/confirmation and retention provisions. |
| P12 | Section 11 | Relevant civil-court powers: discovery/inspection, attendance/examination on oath, compelling records, affidavits, commissions and other prescribed matters. |
| P13 | Section 11A(1)(a) | Reporting entity verifies identity of clients and beneficial owners in prescribed manner. Do not map to Section 12. |
| P14 | Sections 4 and Schedule Part A paragraph 2 | Rigorous imprisonment 3–7 years plus fine; specified Part A paragraph 2 scheduled-offence cases may extend to 10 years. |
| P15 | Sections 43–44 | Central Government designates Court(s) of Session after consultation with Chief Justice of High Court; include exclusive trial/cognizance framework if asked. |

## C. DPDP — 16 proposed acceptance rubrics

Temporal rule: as at 11 December 2026, most substantive obligations commence 13 May 2027. Keep definition commencement, operative duty commencement and Rules commencement as separate metadata fields.

| ID | Provision | Minimum answer elements for full credit | Temporal label as at 11 Dec 2026 |
|---|---|---|---|
| D01 | 2(i) | Data Fiduciary determines purpose and means alone or jointly. | Definition in force |
| D02 | 2(j) | Individual to whom personal data relates; include statutory representative treatment where relevant. | Definition in force |
| D03 | 2(t) | Data about an individual identifiable by or in relation to such data. | Definition in force |
| D04 | 2(u) | Unauthorised processing or accidental disclosure, acquisition, sharing, use, alteration, destruction or loss of access. | Definition in force |
| D05 | 5 | Notice itemises personal data and purpose; explains rights/complaint mechanism and prescribed information/links. | Prospective: 13 May 2027 |
| D06 | 7(a) | Voluntarily provided data for specified purpose, with no indication of refusal. | Prospective: 13 May 2027 |
| D07 | 9(1)–(2) | Child well-being restriction; no tracking/behavioural monitoring or targeted advertising, subject to statutory/rule exemptions. | Prospective: 13 May 2027 |
| D08 | 9(1), 9(3) | Verifiable consent of parent/lawful guardian; prescribed verification and exemptions. | Prospective: 13 May 2027 |
| D09 | 2(g), 6(7)–(9) | Consent Manager definition; platform enables give/manage/review/withdraw; separate 6(9) obligation from 6(7)–(8). | Definition in force; 6(9) from 13 Nov 2026; 6(7)–(8) prospective 13 May 2027 |
| D10 | 2(z), 10 | SDF is Data Fiduciary/class notified by Central Government; enhanced obligations require separate section 10 elements. | Definition in force; section 10 prospective |
| D11 | 2(l), 10(2)(a) | DPO definition; distinguish it from SDF duty to appoint India-based DPO. | Definition in force; appointment duty prospective |
| D12 | 14 | Data Principal may nominate another individual to exercise rights in death/incapacity, in prescribed manner. | Prospective: 13 May 2027 |
| D13 | 12 | Rights to correction, completion, updating and erasure, subject to legal retention requirements. | Prospective: 13 May 2027 |
| D14 | 8(5) | Reasonable security safeguards to prevent personal data breach; include processor/contract context where relevant. | Prospective: 13 May 2027 |
| D15 | 3(b) | Extra-territorial scope only where processing outside India is connected with offering goods/services to Data Principals in India; include statutory exclusions. | Prospective: 13 May 2027 |
| D16 | 8(5), 33, Schedule | ₹250 crore is Schedule maximum for breach of section 8(5), not a universal penalty for every security incident. | Prospective: 13 May 2027 |

## D. Metadata required for each future gold item

Each item in a new benchmark version should carry:
- stable question ID and prior-version ID;
- entity/scope applicability;
- instrument title, number, issuer and jurisdiction;
- source URL and retained source-file SHA-256;
- provision/paragraph and exact page/paragraph locator;
- publication, amendment, commencement and as-of dates as separate fields;
- answer checklist and disallowed overgeneralizations;
- source version status (current, historical/superseded, future-commencing);
- reviewer and approval status;
- corpus document ID and retrieval-chunk provenance, once independently verified.

## E. Known unresolved evaluation blockers

1. The current live KYC corpus has a generic label shared by 2016 and 2025 material; this rubric cannot prove edition-specific retrieval.
2. The 180 concept-by-entity applicability matrix remains candidate-only and unscored.
3. The author-supplied 51-question Flat-vs-Graph results have no per-question evidence package attached here; they are not independently reproduced.
4. The separate 63-question live evaluation is not run.
5. No human legal/compliance sign-off has been supplied.
6. This rubric has not been run against generated answers or the live retrieval stack.

## F. Preservation statement

This is a proposed, versioned review artifact only. No existing benchmark question, anchor, gold answer, IFCB-10K file, external dataset, frozen model/SHAP artifact, frontend asset, ChromaDB collection, Neo4j graph or live corpus was changed.


## KYC temporal source correction — 11 December 2026

The official RBI Commercial Banks KYC master-direction page (ID 13141) displays **Updated as on November 27, 2026**, and the RBI Previous Versions page identifies the September 18, 2026 prior snapshot. The December 29, 2025 date is the first amendment instrument date, not the current consolidated-page date. See the official current page: https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141 and the official prior-version page: https://www.rbi.org.in/scripts/NotificationPreVersion.aspx?Histid=319&id=13141.

The K09 rubric asks only for the low-risk 10-year interval; paragraph 42(2)'s temporary accommodation is conditional and uses the later of 30 June 2026 or one year after the due date. The K20 rubric asks only for the high-risk 2-year interval. Do not grade either question as though it asks for all three risk bands. The 27 November 2026 Second Amendment is included in the current consolidated text, but its new SOP commencement remains 1 July 2027 or an earlier date selected by a bank.
