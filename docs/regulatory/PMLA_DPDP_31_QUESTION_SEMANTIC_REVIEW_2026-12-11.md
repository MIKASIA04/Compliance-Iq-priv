# PMLA and DPDP question/anchor semantic review

**Date:** 11 December 2026  
**Scope:** P01–P15 (Prevention of Money-Laundering Act, 2002) and D01–D16 (Digital Personal Data Protection Act, 2023) in `Backend/data/eval/make_questions.py`.  
**Purpose:** review question/anchor alignment, legal-context completeness and date-sensitive applicability before these items are used as retrieval gold labels.

## Status and limits

This is an offline technical question-design review, not legal advice or human compliance sign-off. It inspects the benchmark strings and flags where a short phrase is insufficient to establish a complete answer. It does not establish that the indexed source chunks are complete, current, correctly versioned or retrievable.

**Critical DPDP commencement qualification:** the Act's commencement notification G.S.R. 843(E), dated 13 November 2025, phases commencement. Sections 2 and 18–26, 35, 38–43 and parts of section 44 commenced on publication; section 6(9) and section 27(1)(d) commenced one year later; sections 3–17 and the remaining listed provisions commence eighteen months after publication (13 May 2027). Accordingly, as at this review date (11 December 2026), the DPDP definitions in section 2 are in force, but the substantive duties in sections 3–17 represented by many D04–D15 questions are not yet in force. Do not describe these as currently operative compliance duties before their notified commencement. The benchmark must store provision-level commencement metadata and an as-of date. Official Gazette: https://egazette.gov.in/WriteReadData/2025/267647.pdf

The Digital Personal Data Protection Rules, 2025 also have phased commencement under Rule 1(2)–(4); Rules 3, 5–16, 22 and 23 commence eighteen months after publication. Official Gazette: https://egazette.gov.in/WriteReadData/2025/267650.pdf

## PMLA P01–P15 review

| ID | Existing focus | Review finding / required context | Evaluation treatment |
|---|---|---|---|
| P01 | Offence of money-laundering | The anchor captures the amended section 3 proceeds-of-crime phrase, but omits the opening conduct elements (attempts, knowingly assists, is a party or is actually involved) and the 2019 Explanation's continuing-activity clarification. | Require the full section 3 test; do not score the excerpt alone as a complete answer. |
| P02 | Transaction records to be maintained | Question and section 12 anchor align broadly. The answer must distinguish transaction records from client identity/account-file records and include prescribed information sufficient to reconstruct individual transactions. | Keep; gold evidence should identify the record categories and prescribed particulars, not just repeat “all transactions”. |
| P03 | Transaction record retention period | The five-year phrase is aligned to transaction records, but must not be generalized to every record type. The client identity/account-file retention rule is separately measured from the end of the business relationship or account closure, whichever is later, under the applicable Rules. | Keep narrowly scoped to transaction records; explicitly contrast other record classes in answer rubric. |
| P04 | Presumption under section 24 | Anchor is directionally correct but needs the statutory trigger: where proceeds of crime or property are found in possession/control of a person in proceedings relating to proceeds of crime, the Authority/Court shall presume involvement unless contrary is proved. | Keep; require trigger and rebuttable nature, not an unqualified presumption. |
| P05 | Appointment of Adjudicating Authority | The anchor is too short to capture the statutory composition/qualification and appointment framework. | Keep only as a narrow appointment question; gold answer should cite section 6 and any applicable notification/appointment details separately. |
| P06 | Power of survey | Low-overlap flag is justified: the current anchor fragment (“at which any act constituting…”) is not the operative survey threshold by itself. | Expand gold evidence to Section 16(1): material in the authorised officer's possession, reasons to believe recorded in writing that an offence under Section 3 has been committed, the officer's assigned area (or authorisation by the officer assigned that area), and the statutory place/activity conditions. Include the related survey powers and limits. |
| P07 | Search power | The anchor captures a location/search phrase but omits the preconditions and safeguards for search under section 17, including recorded reasons to believe, authorisation, and statutory handling/retention requirements. | Keep; score full section 17 conditions, not mere power to enter/search. |
| P08 | Arrest | “Reason to believe” and written recording are necessary but not the whole section 19 procedure. The answer should include communication of grounds and production before the appropriate court within the statutory period, alongside the applicable authorisation requirement. | Keep; gold rubric must include procedural safeguards and avoid presenting the threshold alone as sufficient. |
| P09 | Bail restriction | Anchor identifies section 45's twin conditions but not their full operation, including the Public Prosecutor opportunity and the court's satisfaction tests, and the statutory exceptions/provisos and constitutional interpretation context. | Keep; answer rubric must capture both conditions and applicable exceptions; avoid simplistic “non-bailable” only. |
| P10 | Company officers' liability | Anchor captures the “in charge of and responsible to” test, but section 70 also has the company-liability rule and due-diligence / lack-of-knowledge defence; directors/managers/secretaries/other officers can be covered where consent, connivance or neglect is proved. | Keep; require statutory defences and officer-specific limb. |
| P11 | Provisional attachment duration | 180 days is a maximum period, not an automatic attachment period. Under the third proviso to Section 5(1), exclude any period during which the High Court stays the proceedings and allow a further period not exceeding 30 days from vacation of the stay. Also include the reason-to-believe/recorded-material threshold and adjudication/confirmation mechanics. | Keep; gold answer should state maximum and distinguish provisional attachment from subsequent adjudication/confirmation. |
| P12 | Adjudicating Authority civil-court powers | Anchor is generic and omits the enumerated procedural powers under section 11 (summons, attendance, discovery/production, evidence on affidavit, commissions and prescribed matters). | Keep; require examples of powers and the limited statutory purpose. |
| P13 | Reporting entity identity verification | Map this identity-verification duty to Section 11A(1)(a), not Section 12. The answer must include both clients and beneficial owners, prescribed manner and applicable PML Rules/KYC framework. | Keep; do not treat this bare sentence as a full operational CDD standard. |
| P14 | Imprisonment range | “3 to 7 years” is only the general range. Section 4 provides a possible extension to 10 years where proceeds relate to an offence specified in paragraph 2 of Part A of the Schedule; a fine is also prescribed. | Retain “general” in the question and require the NDPS-related statutory exception and fine in the answer. |
| P15 | Special Courts | Anchor captures designation of Courts of Session but omits the Central Government's consultation with the Chief Justice of the High Court and the statutory trial/jurisdiction framework in section 43–44. | Keep; answer should distinguish designation from jurisdiction and trial powers. |

### PMLA anchor-audit flags

The checked-in 71-record triage report flags P01 and P06 for low question-overlap. The review confirms P06's phrase is too fragmentary to serve as a complete evidence span. P01's lexical overlap flag is not a reason to weaken the anchor; it needs full section 3 coverage. No PMLA phrase is listed among the 13 not-found records in that report. Phrase presence is not semantic validation.

## DPDP D01–D16 review

| ID | Existing focus | Review finding / required context | Evaluation treatment |
|---|---|---|---|
| D01 | Data Fiduciary definition | Section 2 definition is appropriately targeted; “alone or in conjunction” and purpose/means determination are essential. | Keep; section 2 is in force as at review date. |
| D02 | Data Principal definition | Correctly targets the individual to whom personal data relates. | Keep; section 2 is in force. |
| D03 | Personal data definition | Correctly targets identifiable individual-related data; avoid narrowing to directly identifying data only. | Keep; section 2 is in force. |
| D04 | Personal data breach | Definition anchor is appropriate but should preserve both unauthorised processing and accidental disclosure/acquisition/sharing/use/alteration/destruction/loss of access. The related section 8 breach-notice duties have a later commencement date. | Keep as a definition question; distinguish definition (section 2) from not-yet-commenced operational duties (section 8). |
| D05 | Notice contents | Anchor is incomplete: section 5 requires an itemised description of personal data and specified purpose, manner to exercise rights and make complaint, and prescribed information/links. | Expand expected evidence; section 5 is not in force until 13 May 2027. |
| D06 | Legitimate use under section 7(a) | Anchor omits that the Data Principal voluntarily provided personal data for the specified purpose and has not indicated refusal to such use. | Expand answer rubric; section 7 is not in force until 13 May 2027. |
| D07 | Child tracking/targeted advertising | Prohibition is not absolute: section 9 contains prescribed exceptions and the Act enables exemptions for specified classes/conditions. | Require the general prohibition plus applicable statutory/rule exceptions; section 9 is not in force until 13 May 2027. |
| D08 | Verifiable parental consent | Anchor captures parental/lawful guardian consent but omits the age definition, verifiability, and any notified exemptions/conditions. | Keep; include exception/verification context; section 9 is not in force until 13 May 2027. |
| D09 | Consent Manager functions | The question's stated functions (“give, manage, review and withdraw”) map to the Consent Manager definition in Section 2(g), which commenced on 13 November 2025. Do not map this definition question to Section 6(7) alone. Separately record that operational Consent Manager duties/standards under Section 6(7)–(8) have the later 13 May 2027 commencement. | Expand evidence; section 6(7)–(8) and related operational provisions are not in force until 13 May 2027 (section 6(9) has its own one-year commencement). |
| D10 | Significant Data Fiduciary | Definition alone is insufficient to explain designation factors and enhanced obligations. | Keep as a definition question; distinguish section 10 duties from definition; section 10 is not in force until 13 May 2027. |
| D11 | Data Protection Officer | The anchor maps to the Data Protection Officer definition in Section 2(l), which commenced on 13 November 2025. Separately, the Significant Data Fiduciary appointment duty in Section 10(2)(a) requires an India-based DPO responsible to the Board/governing body and commences on 13 May 2027. Do not conflate the in-force definition with the future operative appointment duty. | Expand answer rubric; section 10 is not in force until 13 May 2027. |
| D12 | Nominee after death/incapacity | Anchor omits that nomination is exercised in the manner prescribed and relates to the Data Principal's rights under the Act. | Keep; section 14 is not in force until 13 May 2027. |
| D13 | Correction and erasure rights | Anchor is a heading-like fragment; section 12 includes correction, completion, updating and erasure, subject to retention requirements and other applicable law. | Expand evidence; section 12 is not in force until 13 May 2027. |
| D14 | Security safeguards | Anchor identifies the duty but omits reasonable safeguards, including those to prevent personal data breach, and the related processor/contract context. | Expand answer rubric; section 8 is not in force until 13 May 2027. |
| D15 | Extra-territorial application | Anchor captures the goods/services limb but omits that the processing must be in connection with offering goods or services to Data Principals within India; section 3 exclusions also matter. | Keep; section 3 is not in force until 13 May 2027. |
| D16 | Maximum penalty for security-safeguard failure | ₹250 crore is the Schedule's maximum for breach of section 8(5), but section 33 penalty imposition, the Schedule and the underlying section 8 duty have phased commencement. The triage report also flags low question-overlap. | Keep only with the precise failure (section 8(5)) and as-of date; do not describe the penalty as presently applicable before the relevant provisions commence. |

### DPDP commencement table (as at 11 December 2026)

| Provision group | Commencement under G.S.R. 843(E) | Benchmark implication |
|---|---|---|
| Section 2 definitions and sections 18–26 etc. | 13 Nov 2025 | Definitions D01–D04, D09 (Section 2(g)) and D10–D11 (Sections 2(z), 2(l)) can be evaluated as in-force statutory definitions. |
| Section 6(9) and section 27(1)(d) | 13 Nov 2026 | Treat these separately; do not infer all consent-manager/Board provisions commenced. |
| Sections 3–17 and most operative duties in D05–D16 | 13 May 2027 | These are future-commencement requirements on the review date; label as prospective/as-of 2027, not current duties. |

The notification's 18-month commencement date is calculated from its Gazette publication date of 13 November 2025. Store the actual commencement date in each provision-level gold record rather than deriving it at query time.

## Recommended benchmark metadata

For each PMLA/DPDP gold record, add:
- exact Act/instrument ID and official title;
- section/subsection and Schedule/Rule references;
- source edition, official URL, retrieval timestamp and SHA-256;
- publication/amendment date and provision-specific commencement date;
- benchmark `as_of_date`;
- required answer elements and exclusions;
- whether the question tests a definition, duty, power, procedure, defence, exception or penalty;
- legal-review status separate from automated phrase-audit status.

## Required benchmark corrections (versioned only)

1. **P01:** retain, but replace the single phrase-only gold span with the full section 3 elements and Explanation.
2. **P06:** replace the fragmentary anchor with a full section 16 evidence span and threshold.
3. **P14:** add the section 4 proviso (up to 10 years for the specified Schedule Part A offence) and fine to the expected answer.
4. **D05–D16:** attach explicit provision commencement dates; most substantive duties/penalties are future-commencement as at 11 Dec 2026.
5. **D16:** state section 8(5) precisely and distinguish maximum scheduled penalty from present enforceability.
6. Do not silently change the frozen 51-question benchmark. Publish any revised questions/gold evidence as a new benchmark version with an ID mapping.

## Disposition

- 15 PMLA and 16 DPDP question/anchor pairs inspected.
- P01, P06, P14 and D05–D16 need richer evidence/temporal metadata or narrower expected-answer criteria.
- DPDP section 2 definitions are in force, but most operational provisions represented by this benchmark do not commence until 13 May 2027.
- The phrase-audit report's P01, P06 and D16 low-overlap flags are recorded as diagnostic warnings, not accuracy findings.
- No question JSON, benchmark anchor, source corpus, extraction allow-list, regulation registry, Neo4j graph, ChromaDB collection, IFCB-10K, external dataset, model/SHAP artifact or frontend asset was modified.
- Human legal/semantic validation remains pending.


## Official-source cross-check addendum — PMLA and DPDP — 11 December 2026

This addendum records a targeted source pass against the official Gazette/MeitY material and current section-level consolidated PMLA text. IndiaCode/eCourts section pages are useful section-level transcription and amendment-history aids, but the Gazette/official Act remains the controlling primary source. The existing 31-question review remains an offline technical review, not legal advice.

### PMLA provisions cross-checked

| Question | Provision | Source finding | Gold-answer control |
|---|---|---|---|
| P01 | Section 3 | The operative wording includes attempts, knowingly assists, knowingly is a party, or actual involvement in a process/activity connected with proceeds of crime. The Explanation enumerates concealment, possession, acquisition, use, projecting or claiming as untainted property and treats the process/activity as continuing while the person is enjoying proceeds in the specified ways. | Require the statutory conduct element and the proceeds-of-crime connection; a phrase-only “projecting as untainted” hit is insufficient. |
| P04 | Section 24 | The operative 2013-substituted text distinguishes a person charged with the Section 3 offence (Authority/Court **shall**, unless contrary proved, presume proceeds are involved) from **any other person** (Authority/Court **may** presume). | Preserve the shall/may distinction and the Section 3 charge trigger. Do not describe both limbs as mandatory presumptions. |
| P06 | Section 16(1) | Survey power depends on material in the authorised officer's possession, recorded reasons to believe that a Section 3 offence has been committed, the assigned area or valid authorisation, and the specified place/activity connection. | The phrase fragment alone cannot be scored as a complete answer. |
| P11 | Section 5(1), third proviso | 180 days is the outer provisional-attachment period, with the High Court stay period excluded and a further period not exceeding 30 days after vacation of stay. | State maximum duration and exclusions; distinguish provisional attachment from adjudication/confirmation. |
| P13 | Section 11A(1)(a) | The identity-verification duty is located in Section 11A, not Section 12. It concerns identity of clients and beneficial owners in the prescribed manner. | Correct the question's source mapping; do not attribute identity verification to the general record-maintenance section. |

Sources:
- PMLA section 3 text and amendment history: https://indiacode.ecourtsindia.com/pmla/section/3/
- PMLA section 24 operative shall/may distinction and 2013 substitution: https://indiacode.ecourtsindia.com/pmla/section/24/
- Official India Code PMLA Act PDF (primary statutory publication): https://www.indiacode.nic.in/bitstream/123456789/15402/1/moneylaunderingact2002.pdf

The section 3 and section 24 cross-checks corroborate the previously recorded P01/P04 corrections. The other PMLA questions (P02, P03, P05, P07–P10, P12, P14, P15) still need their own full source-section pass before the entire PMLA set can be called source-checked. Existing desk-review notes identify their missing elements, but that is not equivalent to individual official-text verification.

### DPDP commencement cross-check

The official Gazette notification G.S.R. 843(E), dated 13 November 2025, appoints different commencement dates:
- **13 November 2025:** Section 2 definitions and the provisions specifically listed in clause (a) of the notification.
- **13 November 2026:** Section 6(9) and Section 27(1)(d), one year after Gazette publication.
- **13 May 2027:** Sections 3–5, Sections 6(1)–(8) and 6(10), Sections 7–17, most of Section 27, and the other provisions listed in clause (c), eighteen months after publication.

As at 11 December 2026, the Act's definitions are in force, while most substantive duties represented by D05–D08 and D12–D16 are not yet in force. D09 and D11 require careful separation:
- D09's Consent Manager **definition** is Section 2(g), in force from 13 November 2025; operational duties in Section 6(7)–(8) commence 13 May 2027, while Section 6(9) commenced 13 November 2026.
- D11's Data Protection Officer **definition** is Section 2(l), in force from 13 November 2025; the SDF appointment duty in Section 10(2)(a) commences 13 May 2027.

Official sources:
- Gazette G.S.R. 843(E): https://egazette.gov.in/WriteReadData/2025/267647.pdf
- MeitY official DPDP Rules and notification document listing: https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa
- India Code commencement-notification transcription (secondary aid): https://indiacode.ecourtsindia.com/rules/enforcement-timeline-for-the-dpdp-act-e1be0965/

The commencement schedule above is verified against the Gazette text. The DPDP substantive question set is still a prospective-law retrieval set for the 13 May 2027 commencement, not a test of duties already enforceable on 11 December 2026. Store the as-of date and provision commencement date in the gold metadata.

### Status after this pass

- 31 question/anchor pairs have been inspected at the question-design level.
- Targeted source-text cross-checks now recorded for P01, P04, P06, P11, P13 and the DPDP commencement instrument.
- This does not mean all 15 PMLA provisions have individually passed a full source check; P02, P03, P05, P07–P10, P12, P14 and P15 remain.
- DPDP's phased commencement is verified at the notification level; individual substantive provision answer-completeness and rules/corrigendum interactions still need full review.
- No benchmark question or gold answer was modified; no source corpus, Neo4j graph, ChromaDB collection, IFCB-10K, external dataset, model/SHAP artifact or frontend asset was modified.
- Human legal/semantic validation remains pending.


## Consolidated full-section source verification — 31 questions — 11 December 2026

A further source pass was completed against the Department of Revenue's consolidated PMLA Act PDF and the official Gazette commencement instruments for DPDP. This closes the **offline statutory-source-location check** for all 15 PMLA questions and verifies the DPDP commencement timeline for all 16 DPDP questions. It does not constitute human legal advice, a live retrieval test, or independent approval of gold answers.

### PMLA P01–P15: section-by-section verification

Primary consolidated Act source: Department of Revenue, *The Prevention of Money-Laundering Act, 2002*, including amendment history through the listed amending Acts (official PDF): https://www.dor.gov.in/files/rules_files/The%20Prevention%20of%20Money-laundering%20Act%2C%202002_2.pdf

| ID | Official section | Verification result and answer elements required |
|---|---|---|
| P01 | 3 | Verified. Include direct/indirect attempt, knowing assistance/party, actual involvement; connection with proceeds of crime; concealment, possession, acquisition, use, projecting/claiming as untainted; and the continuing-activity Explanation. |
| P02 | 12(1)(a), 12(1)(b), and applicable Rules | Verified. Reporting entity maintains transaction records sufficient to reconstruct individual transactions and furnishes prescribed information to the Director. Include attempted or executed transactions where the applicable Rules prescribe them. |
| P03 | 12(3) and 12(4) | Verified. Transaction records under section 12(1)(a): five years from transaction date. Client identity documents, beneficial-owner documents, account files and business correspondence under section 12(1)(e): five years after the business relationship ends or account closes, whichever is later. Keep these categories distinct. |
| P04 | 24(a)–(b) | Verified. For a person charged under section 3, the Authority/Court shall presume unless contrary is proved; for any other person, it may presume. This is the 2013-substituted text. |
| P05 | 6(1)–(3) | Verified. Central Government appoints one or more Adjudicating Authorities by notification; each comprises a Chairperson and two other Members, with prescribed experience/qualification framework. A one-sentence appointment anchor does not describe full composition. |
| P06 | 16(1)–(3) | Verified. Material in possession, recorded reasons to believe a section 3 offence has been committed, assigned area or authorisation, and place/activity connection are threshold elements. The Explanation extends the relevant place to a place where related records/property are stated to be kept. |
| P07 | 17(1)–(4) | Verified. Director/authorised officer threshold and recorded reasons, qualifying suspicion about person/proceeds/records, subordinate authorisation, search/seizure powers, statutory preconditions tied to scheduled-offence report/complaint, sealed transmission and retention application within 30 days must be distinguished. |
| P08 | 19(1)–(3) | Verified. Specified authorised officer, material in possession, recorded reason to believe person guilty of punishable offence, prompt communication of arrest grounds, sealed transmission to Adjudicating Authority and production before Judicial/Metropolitan Magistrate within 24 hours (excluding journey time). |
| P09 | 45(1) and provisos | Verified. For covered Part A scheduled offences punishable above three years: Public Prosecutor opportunity to oppose; if opposed, court satisfaction on reasonable grounds of not guilty and not likely to commit offence while on bail. Include statutory proviso exceptions (under 16, woman, sick or infirm) and read with controlling constitutional/case-law interpretation if making a broader legal claim. |
| P10 | 70(1)–(2) | Verified. Company and every person in charge of and responsible to it at the time are within the provision, subject to lack-of-knowledge/due-diligence defence; director/manager/secretary/other officer liability requires consent, connivance or neglect. |
| P11 | 5(1), third proviso | Verified against the current Department of Revenue consolidated text: provisional attachment up to 180 days, excluding High Court stay period and adding no more than 30 days after vacation. This is distinct from retention periods under sections 20–21. |
| P12 | 11(1)–(3) | Verified. Civil-court-type powers include discovery/inspection, attendance and examination on oath, compelling records, affidavits, commissions and prescribed matters; persons summoned must attend/state truth/produce documents. |
| P13 | 11A(1)(a) | Verified. Identity verification applies to clients and beneficial owners in the prescribed manner. The question must not map this to section 12. |
| P14 | 4 and Schedule Part A paragraph 2 | Verified. General rigorous imprisonment is 3–7 years plus fine; where proceeds relate to an offence specified in paragraph 2 of Part A, maximum imprisonment extends to 10 years. Do not present 3–7 as the only range. |
| P15 | 43(1)–(2), 44(1)–(2) | Verified. Central Government, in consultation with the Chief Justice of the High Court, designates one or more Courts of Session by notification; section 44 sets exclusive trial/cognizance framework and preserves High Court bail powers. |

#### Important source-version reconciliation: P02/P03 and P11

The earlier India Code PDF located in this audit is a stale statutory version for sections 12 and 24. It reproduces an earlier section 12 with ten-year periods and an earlier section 24 formulation. The Department of Revenue consolidated Act PDF instead shows the 2013-substituted section 12 with five-year periods under subsections (3) and (4), and the current section 24 shall/may distinction. Use the Department of Revenue consolidated text and its amendment footnotes for the current statutory wording.

The official consolidated Act confirms section 5(1)'s 180-day period and High Court stay exclusion plus up to 30 days after vacation. A different 90-day/150-day text visible in older or historical reproductions must not be substituted for the consolidated current provision without checking the applicable amendment/version.

Sources for retention:
- Department of Revenue consolidated PMLA Act: https://www.dor.gov.in/files/rules_files/The%20Prevention%20of%20Money-laundering%20Act%2C%202002_2.pdf
- FIU-India FAQ on record retention: https://fiuindia.gov.in/files/FAQs/faqs.html
- Department of Revenue Maintenance of Records Rules, 2005: https://dor.gov.in/files/acts_files/The%20Prevention%20of%20Money-laundering%20%28Maintenance%20of%20Records%29%20Rules%2C%202005_1.pdf

### DPDP D01–D16: question/answer disposition and temporal status

Primary sources:
- DPDP Act, 2023: https://www.indiacode.nic.in/bitstream/123456789/22037/1/a2023-22.pdf
- Commencement notification G.S.R. 843(E), 13 November 2025: https://egazette.gov.in/WriteReadData/2025/267647.pdf
- DPDP Rules, 2025, G.S.R. 846(E): https://egazette.gov.in/WriteReadData/2025/267650.pdf
- MeitY official rules/corrigendum listing: https://www.meity.gov.in/documents/act-and-policies/digital-personal-data-protection-rules-2025-gDOxUjMtQWa

| ID | Provision | Answer completeness / temporal disposition as at 11 Dec 2026 |
|---|---|---|
| D01 | 2(i) | Definition: Data Fiduciary determines purpose and means alone or jointly. In force since 13 Nov 2025. |
| D02 | 2(j) | Definition: individual to whom personal data relates, with statutory representative inclusions for child/person with disability. In force. |
| D03 | 2(t) | Definition: data about an individual identifiable by or in relation to such data. In force. |
| D04 | 2(u) | Definition includes unauthorised processing and accidental disclosure, acquisition, sharing, use, alteration, destruction or loss of access. In force; do not conflate with later section 8 duties. |
| D05 | 5 | Notice must include itemised personal data and purpose, manner to exercise rights/complaint, and prescribed information/links. Section 5 commences 13 May 2027. |
| D06 | 7(a) | Voluntarily provided data for specified purpose, with no indication of refusal. Section 7 commences 13 May 2027. |
| D07 | 9(1)–(2) | General prohibition on processing likely detrimental to child's well-being, tracking/behavioural monitoring and targeted advertising; read with statutory/rule exemptions. Section 9 commences 13 May 2027. |
| D08 | 9(1) and 9(3) | Verifiable consent of parent/lawful guardian, subject to prescribed verification and statutory exemptions. Section 9 commences 13 May 2027. |
| D09 | 2(g), 6(7)–(9) | Definition of Consent Manager is in force from 13 Nov 2025. Operational obligations in 6(7)–(8) commence 13 May 2027; 6(9) commenced 13 Nov 2026. Do not collapse all three into one date. |
| D10 | 2(z), 10 | Definition of Significant Data Fiduciary is in force; designation factors and section 10 enhanced duties commence 13 May 2027. |
| D11 | 2(l), 10(2)(a) | DPO definition is in force from 13 Nov 2025; SDF appointment duty and India-based DPO requirements under section 10(2)(a) commence 13 May 2027. |
| D12 | 14 | Nomination by Data Principal in prescribed manner for rights in event of death/incapacity. Section 14 commences 13 May 2027. |
| D13 | 12 | Rights to correction, completion, updating and erasure, subject to retention/legal requirements. Section 12 commences 13 May 2027. |
| D14 | 8(5) | Reasonable security safeguards to prevent personal data breach; answer should not omit processor/contract context where relevant. Section 8 commences 13 May 2027. |
| D15 | 3(b) | Extra-territorial application only where processing outside India is in connection with offering goods/services to Data Principals within India; consider section 3 exclusions. Section 3 commences 13 May 2027. |
| D16 | 8(5), 33 and Schedule | ₹250 crore is the Schedule maximum for breach of section 8(5), not a blanket penalty for any security event. The underlying section 8 duty and section 33 penalty regime commence 13 May 2027. |

### DPDP Rules commencement reconciliation

The Rules' own Rule 1(2)–(4) commencement schedule is distinct from the Act notification:
- Rules 1, 2 and 17–21: 13 November 2025.
- Rule 4: 13 November 2026.
- Rules 3, 5–16, 22 and 23: 13 May 2027.

The MeitY listing shows a corrigendum published 16 December 2025. Any gold answer relying on a rule affected by that corrigendum must cite the corrected Gazette text and identify the rule version; do not rely on the uncorrected first PDF alone.

### Gold-set and manuscript action list (no benchmark mutation)

1. P01: add complete section 3 conduct elements and continuing-activity explanation to the versioned gold rubric.
2. P03: preserve five-year transaction record rule and separate five-year client/account-file retention rule.
3. P04: preserve shall/may distinction from section 24.
4. P06: replace phrase-only scoring with complete section 16 threshold and limits.
5. P07–P09: include authorisation, procedural preconditions and safeguards.
6. P10: include company defence and officer-specific consent/connivance/neglect limb.
7. P11: retain 180-day ceiling, High Court stay exclusion and up-to-30-day post-vacation period.
8. P13: map identity verification to section 11A(1)(a).
9. P14: add Schedule Part A paragraph 2 exception and fine.
10. P15: include consultation with Chief Justice and section 44 trial/cognizance framework.
11. D01–D04, D09–D11: store definition commencement (13 Nov 2025) separately from later operative duties.
12. D05–D08 and D12–D16: label prospective as at 11 Dec 2026, with 13 May 2027 commencement and relevant Rules commencement.
13. D16: phrase the question precisely around section 8(5) and the Schedule maximum.
14. Publish any revised gold passages/questions as a new benchmark version with explicit old-to-new ID mapping. Do not mutate the frozen question set or existing retrieval corpus.

### Status after consolidated pass

- PMLA: all 15/15 question provisions now have an official consolidated statutory source location and answer-element checklist recorded.
- DPDP: all 16/16 questions now have a provision mapping and commencement classification recorded; individual legal interpretation, exceptions and Rules/corrigendum interactions remain a human review item.
- This closes the **offline statutory source-location/documentation pass**, not R1h as a whole. R1h still requires source PDF/hash capture and edition-level corpus provenance, full answer-level semantic/legal review, amendment mapping for every claim, and authorised live retrieval evidence.
- R1e/R2-6 are unaffected: 51-question figures remain author-supplied and the 63-question live evaluation remains unrun.
- No benchmark JSON, question, anchor, gold answer, live corpus, ChromaDB, Neo4j, IFCB-10K, external dataset, frozen model/SHAP artifact or frontend asset was modified.
- No legal sign-off is claimed.
