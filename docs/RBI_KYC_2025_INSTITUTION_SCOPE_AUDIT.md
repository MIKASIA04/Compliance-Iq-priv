# RBI KYC 2025 institution-scope audit (research note)

**Status:** source-audit note; no regulation registry or retrieval corpus changes are authorised by this note.  
**Reviewed:** 8 December 2026  
**Purpose:** prevent a single commercial-bank KYC instrument from being treated as universally applicable.

## Confirmed from RBI-published material

| Instrument | RBI identifier | Publication / current version evidence | Scope evidence |
|---|---|---|---|
| Commercial Banks – KYC Directions, 2025 | RBI/DOR/2025-26/169 | Issued 28 Nov 2025; RBI previous-version page shows version updated 18 Sep 2026 | RBI applicability clause expressly excludes Small Finance Banks, Payments Banks and Local Area Banks from “Commercial Banks”. |
| Small Finance Banks – KYC Directions, 2025 | RBI/DOR/2025-26/200 | Issued 28 Nov 2025; RBI notification page reports update 27 Nov 2026 | Separate SFB instrument. Its repeal clause says existing KYC directions/instructions/guidelines applicable to SFBs stand repealed, with saving provisions. |
| Payments Banks – KYC Directions, 2025 | RBI/DOR/2025-26/218 | Issued 28 Nov 2025; RBI page reports update 27 Nov 2026 | Separate Payments Bank instrument. Its repeal clause says existing KYC directions/instructions/guidelines applicable to Payments Banks stand repealed, with saving provisions. |
| Regional Rural Banks – KYC Directions, 2025 | RBI/DOR/2025-26/266 | Issued 28 Nov 2025; RBI page reports update 27 Nov 2026 | Separate RRB instrument; RBI page includes a distinct Chapter XI on repeal and other provisions. |
| All India Financial Institutions – KYC Directions, 2025 | RBI/DOR/2025-26/335 | Issued 28 Nov 2025; RBI page reports update 29 Dec 2025 | Separate AIFI instrument. Its repeal clause expressly applies to KYC directions/instructions/guidelines applicable to AIFIs. |
| Non-Banking Financial Companies – KYC Directions, 2025 | RBI/DOR/2025-26/361 | Issued 28 Nov 2025; RBI page reports update 29 Dec 2025 | Separate NBFC instrument. |
| Urban Co-operative Banks – KYC Directions, 2025 | RBI/DOR/2025-26/291 | Issued 28 Nov 2025; RBI page reports update 27 Nov 2026 | Separate UCB instrument (instrument identity/version verified in RBI search listing; clause-level repeal mapping still to be captured). |
| Rural Co-operative Banks – KYC Directions, 2025 | RBI/DOR/2025-26/316 | Issued 28 Nov 2025; RBI page reports update 18 Sep 2026 | Separate RCB instrument (RBI definition identifies State Co-operative Banks and Central Co-operative Banks; clause-level repeal mapping still to be captured). |

## Primary RBI references

- Commercial Banks: https://rbi.org.in/Scripts/NotificationPreVersion.aspx?Histid=319&id=13141
- Small Finance Banks: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13109
- Payments Banks: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090
- Regional Rural Banks: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13040
- AIFI: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12969
- NBFC: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12943

RBI's Small Finance Bank previous-version record also exposes the repeal-and-saving text: https://rbi.org.in/ScriptS/NotificationPreVersion.aspx?Histid=322&id=13109

## Consequences for ComplianceIQ

1. The registry's current `rbi_kyc_2025` entry is explicitly scoped to `commercial_banks`. This is safer than claiming that the Commercial Banks Directions apply to all regulated entities.
2. The registry's single `rbi_kyc_2016` record and single `rbi_kyc_2025 -> SUPERSEDES -> rbi_kyc_2016` edge are not sufficient to represent the 2025 institution-specific framework. The 2025 instruments repeal prior KYC materials **as applicable to their respective entity classes**; that is not evidence that the Commercial Banks instrument alone supersedes the old direction for every class.
3. Do not add one global supersession edge from every new instrument to `rbi_kyc_2016` without verifying the exact predecessor instrument(s), their original scope, and the official repeal/transition language. The current registry's `legacy-regulated-entities` scope is too broad to safely infer those predecessor relationships.
4. Do not update the PDF extraction allow-list or build/rebuild ChromaDB as part of this audit. Each additional instrument needs a canonical ID, exact official PDF, source checksum, title/date/version metadata, institution applicability, repeal/saving evidence, amendment history and tests first.
5. The registry's institution aliases and `institution_applies` mapping need a later controlled expansion. Until then, unsupported institution classes should continue to resolve conservatively as unknown rather than inheriting commercial-bank rules.

## Open verification items

- Capture exact applicability clauses and full repeal/saving clauses for UCB, RCB, NBFC and AIFI, and verify the current consolidated PDFs against the RBI previous-version records.
- Locate and verify the Local Area Banks instrument and its current version. Commercial Banks Directions expressly exclude LABs, so LABs must not be silently routed to the commercial-bank instrument.
- Establish predecessor instruments for each entity class, including whether the former common RBI KYC Master Direction applied to that class at the relevant time, and record the exact repealing circular/instrument.
- Capture each amendment's date, affected paragraphs, and consolidated-version date; do not treat a web-page “updated as on” date as proof that the underlying legal text was changed in a particular way.
- Confirm source PDFs are in the project corpus and compare their SHA-256 hashes to the RBI-published files before any extraction/indexing change.

## Scope and limitations

This is a source-mapping audit, not legal advice and not a complete provision-by-provision interpretation. The confirmed distinctions above are based on RBI notification/master-direction pages and the visible repeal text for SFB, Payments Banks and AIFI. The unresolved items are intentionally marked open. No runtime database, Neo4j, ChromaDB, IFCB-10K, frozen model artifact or frontend source was accessed or modified.


## Addendum — further clause-level verification (8 December 2026)

The following additional points were verified directly against RBI-hosted consolidated direction pages:

| Instrument | Scope / applicability verified | Repeal and saving verified |
|---|---|---|
| Local Area Banks – KYC Directions, 2025 (RBI/DOR/2025-26/243) | Paragraph 3 applies the Directions to Local Area Banks. Current RBI page reports update 27 Nov 2026. | Not yet captured in this addendum; follow-up clause extraction required. |
| Urban Co-operative Banks – KYC Directions, 2025 (RBI/DOR/2025-26/291) | Paragraph 3 defines UCBs as Primary Co-operative Banks under section 5(ccv) read with section 56 of the Banking Regulation Act, 1949. | Paragraph 79 repeals existing KYC directions/instructions/guidelines applicable to UCBs; paragraph 80 preserves accrued rights, liabilities, actions and proceedings. |
| Rural Co-operative Banks – KYC Directions, 2025 (RBI/DOR/2025-26/316) | Paragraph 3 defines RCBs as State Co-operative Banks and Central Co-operative Banks under the NABARD Act, 1981. | Paragraph 79 repeals existing KYC directions/instructions/guidelines applicable to RCBs; paragraph 80 contains saving provisions. |
| NBFC – KYC Directions, 2025 (RBI/DOR/2025-26/361) | Paragraph 3 applies to all categories of NBFCs, for all layers unless specified otherwise, but excludes NBFCs without customer interface. | Paragraph 73 repeals existing KYC directions/instructions/guidelines applicable to NBFCs; paragraphs 74–75 preserve savings and other-law application. |
| AIFI – KYC Directions, 2025 (RBI/DOR/2025-26/335) | Paragraph 3 lists EXIM Bank, NABARD, SIDBI, NHB and NaBFID. | Paragraph 72 repeals existing KYC directions/instructions/guidelines applicable to AIFIs; paragraph 73 contains saving provisions. |

### Additional RBI primary references

- Local Area Banks: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13064
- Urban Co-operative Banks: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014
- Rural Co-operative Banks: https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12988
- NBFC: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12943
- AIFI: https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12969

### Amendment inventory found on RBI's official amendment index

RBI's amendment index lists 29 December 2025 KYC Amendment Directions for Commercial Banks, Urban Co-operative Banks, Small Finance Banks, Rural Co-operative Banks, Regional Rural Banks, Payments Banks, NBFCs, Local Area Banks, Asset Reconstruction Companies and AIFIs. The index also lists 11 December 2025 amendments for RRBs, Payments Banks, NBFCs, LABs, ARCs and AIFIs. This is an inventory signal only: each amendment's actual paragraph changes and commencement must be captured from its own circular before the registry or corpus is updated.

Official index: https://www.rbi.org.in/Scripts/Fs_AmendmentDirections.aspx

### Updated implementation conclusion

- LAB is now confirmed as a distinct 2025 KYC scope and must not inherit the Commercial Banks direction.
- UCB, RCB, NBFC and AIFI repeal-and-saving clauses are now confirmed at the direction level, but predecessor identities are still not fully resolved. The repeal text refers to prior KYC materials applicable to each respective class; it does not identify a single universal predecessor ID in the clause itself.
- The 2025 framework also includes an Asset Reconstruction Companies (ARC) KYC direction, visible in RBI's amendment index. ARC should be added to the scope inventory and separately audited before implementation; it was omitted from the initial list above.
- The source mapping remains a research note. No registry, extraction allow-list, PDF corpus, ChromaDB collection or graph data was changed. The next safe step is to obtain the exact circular dated 28 November 2025 referenced by the repeal clauses (DOR.RRC.REC.302/33-01-010/2025-26), then map each entity-specific prior instrument and the related 2025/2026 amendments.


## Addendum — umbrella withdrawal circular and ARC verification (8 December 2026)

### Umbrella circular identified

RBI/2025-26/100, DOR.RRC.REC.302/33-01-010/2025-26, dated 28 November 2025, is titled **Consolidation of Regulations – Withdrawal of circulars**. RBI states that 244 Master Directions consolidate Department of Regulation instructions and that 9,445 circulars listed in its annex, either consolidated or obsolete/redundant, are withdrawn and repealed with immediate effect. The circular preserves actions taken or initiated under the repealed directions, instructions or guidelines, which continue to be governed by the former provisions.

Official RBI circular: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx?Id=13170

**Important modelling distinction:** this umbrella circular establishes a broad withdrawal event for the circulars in its annex. It does not, by itself, identify which historical KYC instruction applied to each institution type. The annex must be inspected and the relevant entries matched to each institution-specific 2025 KYC direction before assigning canonical predecessor IDs. Avoid treating the general withdrawal circular as proof that every entity class shared the same predecessor document.

### Asset Reconstruction Companies (ARC) — primary instrument confirmed

RBI publishes a separate **Asset Reconstruction Companies – Know Your Customer Directions, 2025**, identifier RBI/DOR/2025-26/377, dated 28 November 2025, updated as on 29 December 2025. Paragraph 3 applies it to all ARCs. The consolidated page shows a 29 December 2025 amendment affecting paragraph 59, concerning responsibility for identity/address verification when relying on CKYCR records.

- Consolidated RBI direction: https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12927
- Amendment circular: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13234&Mode=0

The amendment is not a wholesale replacement of the direction; it inserts an explanation into paragraph 59. The amendment index also lists ARC among the 29 December 2025 KYC amendment instruments.

### Local Area Banks — repeal/saving clause now confirmed

The Local Area Banks KYC Directions previous-version page shows paragraph 79 repealing existing KYC directions/instructions/guidelines applicable to Local Area Banks, expressly referring to the 28 November 2025 umbrella circular. Paragraph 80 preserves actions and accrued rights/liabilities and related proceedings. The consolidated direction page reports an update as at 27 November 2026.

- RBI previous-version page and repeal text: https://rbi.org.in/ScriptS/NotificationPreVersion.aspx?Histid=236&id=13064

### 2026 amendments materially change the audit's freshness

The RBI amendment index now lists **27 November 2026** KYC amendment directions for Payments Banks, Urban Co-operative Banks (second amendment), Regional Rural Banks (second amendment), Local Area Banks, Small Finance Banks and Commercial Banks. Therefore, the earlier 2025 amendment inventory is incomplete for a current-as-of-8-December-2026 audit. Each of these 2026 instruments must be inspected for exact changed paragraphs and commencement before updating the consolidated registry metadata.

- RBI amendment index: https://www.rbi.org.in/Scripts/Fs_AmendmentDirections.aspx

### Updated predecessor-mapping decision

The umbrella circular is now identified, but predecessor mapping is **not yet complete**. Next inspect its annex for the exact withdrawn KYC circulars/instructions and map each entry to the relevant institution class. For each entity-specific 2025 direction, record (a) its own scope, (b) its repeal clause, (c) annex-listed predecessor circular IDs relevant to that class, (d) amendment instruments and paragraph-level effects, and (e) the consolidated version date. Only then create registry edges. Keep legacy documents queryable for historical as-of dates and preserve the distinction between repeal of a circular and a later direction superseding a particular instrument.

No production registry, extraction allow-list, source PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified.


## Addendum — annex-level predecessor evidence (8 December 2026)

### The RBI annex does identify the 2016 KYC Master Direction

The annex linked from RBI/2025-26/100 was opened and searched directly. It lists:

- Annex item 94: **DBR.AML.BC.No.81/14.01.001/2015-16**, *Master Direction - Know Your Customer (KYC) Direction, 2016 (Updated as on 06-11-2024)*, dated 6 November 2024.
- Annex item 95: **DOR.AML.REC.49/14.01.001/2024-25**, *Amendment to the Master Direction - Know Your Customer (KYC) Direction, 2016*, dated 6 November 2024.
- Annex item 407: the same KYC Master Direction, earlier updated as on 9 August 2019.
- Annex item 408: **DBR.AML.BC.No.11/14.01.001/2019-20**, *Amendment to Master Direction (MD) on KYC*, dated 9 August 2019.
- Annex item 514: **DBR.AML.BC.48/14.01.01/2016-17**, *Compliance to Provisions of Master Direction on Know Your Customer (KYC)*, dated 15 December 2016.
- Annex item 515: **DBR.AML.BC.47/14.01.01/2016-17**, *Amendment to Master Direction on Know Your Customer*, dated 8 December 2016.

RBI annex source: https://www.rbi.org.in/Scripts/NotificationUserWithdrawnCircular.aspx

This establishes that the 2016 Master Direction and at least these listed amendments are among the circulars withdrawn by the umbrella circular with immediate effect. It does **not** establish that the 2016 Master Direction was the sole predecessor for every institution class: the same annex also lists distinct older institution/department-specific KYC material, including RRB/RCB and UCB circulars.

### Evidence of additional institution-specific legacy instructions

The annex includes older RRB/RCB KYC material, for example:

- **RPCD.RRB.RCB.AML.BC.No.39/07.51.018/2014-15**, dated 31 October 2014, concerning KYC/AML/CFT clarifications for RRBs and RCBs.
- **RPCD.RRB.RCB.AML.BC.No.31/07.51.018/2014-15**, dated 9 September 2014, concerning customer due diligence measures.
- **RPCD.RRB.RCB.AML.BC.No.14/07.51.018/2014-15**, dated 21 July 2014, concerning KYC/AML/CFT and PMLA obligations.

The annex also includes historic UCB KYC circulars, for example **UBD.BPD.(PCB).MC.No./12.05.001/2010-2011**, dated 1 July 2010, and **UBD.BPD.(PCB).MC.No.16/12.05.001/2010-2011**, also dated 1 July 2010.

Therefore the correct data model is not simply “all 2025 instruments supersede one 2016 ID”. The registry should represent (i) the 2016 Master Direction withdrawal, (ii) legacy class-specific circular withdrawals, and (iii) each entity-specific 2025 KYC direction as a current consolidated instrument, with source-specific relationships and evidence. A withdrawal event is not automatically identical to a direct one-to-one supersession edge.

### Cross-check from RBI's separate authorised-person circular

RBI/2025-26/99, dated 28 November 2025, says the 2016 Master Direction has been substituted by KYC instructions applicable separately to each type of DoR-regulated entity. For authorised persons not regulated by DoR, the circular directs application of the NBFC KYC Directions, 2025. This is useful explicit transition evidence for that circular's stated authorised-person scope, but should not be stretched beyond its scope.

Official RBI source: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13169&Mode=0

### Updated implementation decision

- The 2016 KYC Master Direction is now confirmed in the withdrawal annex; the prior audit's statement that predecessor identities were wholly unresolved should be narrowed accordingly.
- The 2016 direction can be recorded as a withdrawn historical instrument, with withdrawal effective 28 November 2025 under RBI/2025-26/100.
- Do not yet create a blanket direct `SUPERSEDES` edge from every 2025 institution-specific direction to the 2016 ID. The annex shows additional class-specific legacy circulars, and a complete predecessor map requires matching the relevant annex entries to each class and checking each direction's repeal clause.
- Do not delete historical instruments or their source text: historical as-of retrieval and the RBI saving clause require retention of legacy content, with current-status metadata distinguished from historical validity and saved proceedings.

No application code, registry, source PDFs, vector store, graph database, IFCB-10K, frozen model artifacts or frontend source was modified.


## Addendum — transition-scope precision and status semantics (8 December 2026)

### Do not conflate three different regulatory events

The source review supports keeping these events distinct in the data model:

1. **Withdrawal/repeal of listed circulars:** RBI/2025-26/100 withdraws the 9,445 circulars actually listed in its annex, effective 28 November 2025. Its saving clause preserves actions taken or initiated under those repealed materials.
2. **Issue of an institution-specific consolidated KYC direction:** each 2025 KYC direction says that existing KYC directions/instructions/guidelines applicable to that institution class stand repealed, referring to RBI/2025-26/100. The wording is class-scoped; it does not identify one predecessor ID per entity in the clause.
3. **Amendment of a current direction or cross-reference in another regulatory instrument:** these may update a paragraph or redirect references without being a wholesale supersession of the KYC direction itself.

Suggested relationship vocabulary for a future schema (not yet implemented): `WITHDRAWN_BY` for a circular explicitly listed in the umbrella annex; `CLASS_SCOPE_REPEAL_NOTICE` for the entity-specific repeal clause; `AMENDS` for an amendment instrument; and `CROSS_REFERENCE_REDIRECTS_TO` for a separate instrument that changes a reference. Retain `SUPERSEDES` only where the source establishes a direct successor relationship for the same instrument/scope.

### Explicit cross-reference for payment-system instructions

RBI/2025-26/101 (CO.DPSS.POLC.No.S-955/02-30-010/2025-26), dated 28 November 2025, expressly repeals the 2016 KYC Master Direction and directs that references to it in instructions to Payment System Providers and Payment System Participants be read as references to the **Commercial Banks – KYC Directions, 2025**. Its annex updates cross-references in PPI and Payment Aggregator instructions, among others.

This is a genuine, explicit cross-reference redirection for the stated payment-system instructions. It must not be misread as saying that every PPI issuer or every payment-system participant is itself a “Commercial Bank” for all purposes. The legal mechanism is a reference substitution within the specified instructions.

Official RBI source: https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13171

### Revised registry modelling recommendation

For each canonical instrument, keep at least these independent fields:

- `issued_on`: date the instrument was issued;
- `effective_from`: verified commencement date (do not infer solely from the page's latest-update label);
- `consolidated_as_of`: date of the version being represented;
- `applicability_scope`: institution class and any express exclusions;
- `amendments[]`: amendment instrument ID, issue/commencement date and affected paragraphs;
- `withdrawal_event_id`: umbrella circular and annex entry, where applicable;
- `saving_clause_ref`: exact paragraph and preserved matters;
- `source_url` and `source_checksum`: exact source artifact provenance.

Historical validity and current status must be resolved separately. A repealed instrument may remain relevant to actions, liabilities, investigations or proceedings preserved by a saving clause. The current-status resolver should not delete historical passages or label them universally irrelevant.

### Remaining source gap

The current public RBI withdrawal-annex HTML index can be searched for exact listed circular titles and identifiers, but a complete institution-by-institution predecessor mapping still requires a systematic export/review of all relevant KYC annex rows and comparison against each 2025 direction's repeal clause. This addendum records the exact evidence found so far; it does not claim that the predecessor map is complete.

No production registry, extraction mapping, PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifact or frontend source was modified.


## Addendum — correction to annex indexing and source provenance (8 December 2026)

### Correction: displayed row numbers are not asserted as annex item numbers

Earlier addenda referred to “Annex item 94/95/407/408/514/515”. The RBI search/index material currently available identifies these as displayed row numbers in the withdrawn-circular listing/search result, not independently verified numbered entries in the PDF annex to RBI/2025-26/100. Treat the prior “Annex item” wording as over-specific and do not use those numbers as canonical source identifiers. The stable identifiers are the circular numbers and titles below.

The official RBI withdrawn-circular listing/search result identifies:

- **DBR.AML.BC.No.81/14.01.001/2015-16** — *Master Direction - Know Your Customer (KYC) Direction, 2016 (Updated as on 06-11-2024)*, dated 6 November 2024.
- **DOR.AML.REC.49/14.01.001/2024-25** — amendment to the 2016 KYC Master Direction, dated 6 November 2024.
- **DBR.AML.BC.48/14.01.01/2016-17** — compliance to provisions of the KYC Master Direction, dated 15 December 2016.
- **DBR.AML.BC.47/14.01.01/2016-17** — amendment to the KYC Master Direction, dated 8 December 2016.

Official RBI withdrawn-circular listing: https://rbi.org.in/scripts/NotificationUserWithdrawnCircular.aspx
Official RBI umbrella circular: https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13170

The umbrella circular itself states that 9,445 circulars **listed in its annex** are withdrawn with immediate effect, and that actions taken or initiated under the repealed instruments continue to be governed by their provisions. The withdrawn-circular listing is useful corroborating evidence for the individual circular identities; it is not a substitute for preserving the annex artifact and its exact row/entry locator.

### Scope-specific transition evidence is stronger than generic inference

RBI/2025-26/101 (CO.DPSS.POLC.No.S-955/02-30-010/2025-26), dated 28 November 2025, expressly repeals the 2016 KYC Master Direction and says references to it in instructions to Payment System Providers and Payment System Participants are to be read as references to the Commercial Banks – KYC Directions, 2025. This is a direct, explicit redirect for the stated payment-system instructions. It does not establish that all PSPs/PSPs are commercial banks or that the Commercial Banks KYC Direction governs every entity in every legal context.

Official RBI source: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13171&Mode=0

### RBI's own annual report confirms the consolidation design

RBI's Annual Report describes the 28 November 2025 consolidation as an “as-is” exercise, with separate Master Directions based on applicability to each type of regulated entity. It reports 244 directions across 11 entity categories, including ARCs and Credit Information Companies. This supports maintaining entity-specific scope and avoiding a universal KYC successor assumption.

Official RBI Annual Report: https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1466

### Current verification state

- The 2016 Master Direction and the listed amendments above are corroborated as withdrawn-circular records; the umbrella circular supplies the repeal date/effect and saving rule.
- The exact predecessor map for each 2025 KYC instrument remains incomplete. Do not infer direct `SUPERSEDES` edges merely from inclusion in a general withdrawal list.
- The payment-system cross-reference redirection is explicit and can be represented separately from entity applicability.
- The previous wording about numbered “annex items” is superseded by this correction. Use circular identifiers, exact titles, source URL, and a verified annex locator once the actual annex file is retained in the repository.

No production registry, extraction mappings, PDFs, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was changed.


## Addendum — exact 27 November 2026 KYC amendment identifiers (8 December 2026)

RBI's November 2026 circular index provides exact identifiers for the six KYC amendments issued on 27 November 2026. This upgrades the earlier amendment-index inventory from titles-only to identifier-level evidence.

| Institution / direction amended | RBI circular number | Department reference | Date |
|---|---|---|---|
| Payments Banks – KYC Amendment Directions, 2026 | RBI/2026-2027/316 | DoR.AML.REC.No.266/14-01-001/2026-27 | 27 Nov 2026 |
| Urban Co-operative Banks – KYC Second Amendment Directions, 2026 | RBI/2026-2027/315 | DoR.AML.REC.No.268/14-01-001/2026-27 | 27 Nov 2026 |
| Regional Rural Banks – KYC Second Amendment Directions, 2026 | RBI/2026-2027/314 | DoR.AML.REC.No.265/14-01-001/2026-27 | 27 Nov 2026 |
| Local Area Banks – KYC Second Amendment Directions, 2026 | RBI/2026-2027/313 | DoR.AML.REC.No.264/14-01-001/2026-27 | 27 Nov 2026 |
| Small Finance Banks – KYC Second Amendment Directions, 2026 | RBI/2026-2027/312 | DoR.AML.REC.No.267/14-01-001/2026-27 | 27 Nov 2026 |
| Commercial Banks – KYC Second Amendment Directions, 2026 | RBI/2026-2027/311 | DoR.AML.REC.No.263/14-01-001/2026-27 | 27 Nov 2026 |

Primary RBI sources:
- November 2026 circular index: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx/Scripts/BS_CircularIndexDisplay.aspx
- Amendment Directions index: https://www.rbi.org.in/Scripts/Fs_AmendmentDirections.aspx
- Consolidated SFB KYC page confirms its version updated as at 27 November 2026: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13109
- Consolidated LAB KYC page confirms its version updated as at 27 November 2026: https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13064

**Important limitation:** the circular index establishes title, number, department reference and issue date. It does not, by itself, establish the exact paragraphs amended or whether each change is immediately effective. Those details must be extracted from each individual amendment instrument before registry metadata or legal-answer content is updated. Do not infer paragraph-level effects from the amendment title or file size.

### Current CI and PR check

At commit `0157432def5ec28253248f22b139d4dd432c1714`, GitHub Actions workflow **ComplianceIQ temporal and citation tests** completed successfully. PR #1 remains open, draft and unmerged. This verifies the configured offline test workflow for that commit only; it does not validate RBI source correctness, live Neo4j/ChromaDB integration, or production deployment.

### Next concrete action

Retrieve the six amendment texts above and build a paragraph-level change matrix (old paragraph, new wording, effective date, scope, source citation). The 2025 amendments should be inventoried separately, including ARC and AIFI. Once that matrix is checked against each consolidated direction's “Previous Versions”, update only source-backed metadata and regression tests.

No production registry, extraction allow-list, PDFs, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified in this addendum.


## Addendum — substantive summary of the 27 November 2026 KYC amendments (8 December 2026)

### Common policy change confirmed by RBI's circular descriptions

The six institution-specific amendment circulars dated 27 November 2026 share the same stated policy subject: **Operation of Bank Accounts and Money Mules**. RBI says the 2025 KYC Directions already contained instructions requiring banks to undertake diligence measures and monitor transactions to identify accounts operated as money mules and take appropriate action. RBI reviewed those instructions and decided to direct banks, through a Standard Operating Procedure (SOP), to identify highly suspicious transactions/accounts while protecting genuine customers from inconvenience. The description expressly includes links to money-mule activity, cyber-enabled and other financial frauds, and transactions involving terrorist financing, whether undertaken on one's own behalf or on behalf of another person.

This substantive summary is stated in the RBI notification/index descriptions for the Commercial Banks, Payments Banks, Local Area Banks, Regional Rural Banks, Small Finance Banks and Urban Co-operative Banks amendments. Sources:

- Commercial Banks: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13763&Mode=0
- Payments Banks: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13768&Mode=0
- Local Area Banks: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13765&Mode=0
- Regional Rural Banks: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13766&Mode=0
- Small Finance Banks: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13764&Mode=0
- Urban Co-operative Banks: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13767&Mode=0

### Additional detail visible in the RBI-published amendment text

The accessible RBI-published amendment text includes an SOP process with safeguards and operational controls. The surfaced text specifies, among other things:

- If a direction/instruction under relevant statutory authority is received from police or another competent authority (including a court or tribunal), the bank must comply.
- The account holder is to be notified promptly when communicating digitally, or by end of the next working day otherwise.
- If no direction specifically requiring continuation of a debit hold is received within 30 calendar days after reference to the authority, the bank is to remove the debit hold on day 31, provided it is satisfied with the enhanced due diligence (EDD); otherwise the hold continues and the stated inoperative-account instructions apply.
- Banks are to designate nodal officers for coordination and complaints; publish contact details; acknowledge complaints; resolve them within 30 calendar days; and maintain an MIS to track complaints.

The detailed excerpt above is surfaced from the Commercial Banks amendment text. Do not assume every word or paragraph numbering is identical across all six institution-specific amendments until each full amendment document is directly inspected. Search/index descriptions establish the shared policy objective, not a complete paragraph-by-paragraph diff.

### Impact on ComplianceIQ's modelling

This is not merely a metadata refresh. The amendments introduce operational handling requirements relevant to suspicious-account / money-mule workflows, including authority directions, debit-hold timing, EDD, customer notification, grievance handling and MIS. However, ComplianceIQ should not implement these as universal transaction-screening rules without modelling the relevant institution type and exact instrument wording.

Recommended next artefacts before code changes:

1. Retrieve and preserve each of the six official amendment documents (PDF/HTML) with SHA-256 checksums.
2. Extract exact insertion/replacement instructions and paragraph references from each document.
3. Compare each amendment with the corresponding consolidated 2025 KYC Direction's previous-version history.
4. Produce six institution-specific diffs, including differences in terminology, deadlines, exceptions and commencement.
5. Add tests only after those diffs are verified; distinguish detection, account action, competent-authority hold, EDD, notification and grievance requirements.

### Retrieval limitation

RBI search/index results expose the circular descriptions and the surfaced Commercial Banks SOP text, but direct page opening for several notification URLs failed in the current retrieval session. Therefore this addendum does not claim that all six full amendment texts were independently compared. The exact paragraph-level matrix remains pending. No legal rules were added to application code or the canonical registry.

No production registry, extraction allow-list, PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified.


## Addendum — final money-mule SOP commencement and substantive controls (8 December 2026)

### Critical commencement correction

The final six RBI KYC amendment directions issued on 27 November 2026 come into effect **1 July 2027, or on such earlier date as the individual bank may decide to implement the SOP**. They are not generally effective immediately on issue. This is confirmed by RBI's 27 November 2026 press release and the final Commercial Banks and Local Area Banks amendment texts.

- RBI press release 2026-2027/1584: https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64062
- Commercial Banks final amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13763&Mode=0
- Local Area Banks final amendment: https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13765&Mode=0

The earlier September 2026 draft proposed 1 April 2027 implementation. That is a **draft-only date** and must not be stored as the final commencement date. The final Directions changed the default commencement to 1 July 2027 while allowing earlier bank-level implementation. Registry metadata must support a conditional/optional early adoption date per bank, not a single universal early date.

### Final policy scope and six instruments

RBI's press release confirms the final amendment set covers Commercial Banks, Small Finance Banks, Payments Banks, Local Area Banks, Regional Rural Banks and Urban Co-operative Banks. The 27 November amendments therefore do not, on the evidence reviewed here, constitute a corresponding amendment to the KYC Directions for NBFCs, AIFIs or ARCs. Do not extend the bank SOP to those categories without a separate applicable instrument.

### Substantive controls visible in the final Commercial Banks amendment

The final Commercial Banks amendment defines:

- **Debit Hold:** not allowing any debit from a bank account, or an amount placed under hold.
- **Highly Suspicious Account:** a money-mule account or an account used knowingly or unknowingly to receive, layer or transfer proceeds of a scheduled offence, financial fraud or terrorist-financing transaction, where the bank assesses that further action such as a debit hold is required.
- **Highly Suspicious Transaction:** a suspicious transaction where the bank's assessment or a competent authority's direction makes a debit hold appropriate.
- **Money Mule Account:** an account used on behalf of another person, knowingly or unknowingly, to receive, layer or transfer proceeds of a scheduled offence, financial fraud or terrorist-financing transaction.
- **Jurisdictional Police Authority:** the police/cyber-police station to which a case is routed through NCRP-CFCFRMS, or, where routing is unavailable, the station having jurisdiction over the bank branch/centre servicing the account.
- **NCRP-CFCFRMS:** the National Cybercrime Reporting Portal's Citizen Financial Cyber Fraud Reporting and Management System operated by I4C under MHA.

The final amendment makes clear that **not every suspicious transaction/account is necessarily “highly suspicious.”** The distinction is important: the bank must assess whether a debit hold is warranted to prevent further flow of funds/proceeds, or a competent authority directs such a hold.

The final SOP requires, in summary:

1. Suitable technological and/or other solutions using objective parameters, with safeguards against incorrectly flagging genuine transactions/accounts.
2. A debit hold may be placed on the transaction amount or account; bank policy must require a high degree of suspicion, appropriate higher-level approval, and avoidance of mechanical account-level holds.
3. Prompt customer notification digitally, or by end of the next working day otherwise. The notice must explain the reason, removal process, officer contact details, and request an explanation/supporting documents within seven calendar days.
4. The bank must examine the customer's explanation and decide within seven calendar days of receiving it: remove the hold if satisfied, or continue the hold and report to the jurisdictional police authority with reasons. If no explanation arrives within seven calendar days after notification, continue the hold and report with reasons.
5. Notify the customer promptly of the decision, digitally or by end of the next working day otherwise.
6. After reporting to the police authority, conduct enhanced due diligence.
7. If a competent statutory direction is received, comply with it. If no direction specifically requiring continuation is received within 30 calendar days of referral, remove the hold on day 31 provided the bank is satisfied with EDD; otherwise continue the hold and apply the relevant inoperative-account instructions. Notify the customer of removal/continuation.
8. Designate nodal officers, publish their details, acknowledge complaints, resolve them within 30 calendar days and maintain complaint MIS.
9. Maintain records of debit-hold amounts/accounts, dates, reasons, releases and correspondence for five years from the date the hold is placed (the exact paragraph number varies by institution-specific direction).

The final amendment also says banks may review debit holds already placed before the SOP and apply the SOP suitably for consistency in operationalising it.

Sources for final text:
- Commercial Banks amendment (full text surfaced in RBI notification search result): https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13763&Mode=0
- Small Finance Banks amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13764&Mode=0
- Payments Banks amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13768&Mode=0
- Local Area Banks amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13765&Mode=0
- Regional Rural Banks amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13766&Mode=0
- Urban Co-operative Banks amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13767&Mode=0

### Implications for ComplianceIQ — requirements, not implementation

This SOP should be modelled as a **human-governed account-action workflow**, not as a model prediction that automatically freezes an account. Candidate technical capabilities include explainable alert triage, evidence capture, high-suspicion assessment workflow, approval recording, hold/release event ledger, customer-notification tracking, LEA referral timers, EDD checklist, five-year evidence retention and complaint SLA monitoring. The bank's own policy, applicable instrument, competent-authority directions and authorised personnel remain controlling. The ML risk score alone must never mechanically trigger an account-level debit hold.

For the registry, represent the final issue date (27 November 2026), default effective date (1 July 2027), conditional bank-specific early adoption, institution-specific scope, amendment ID, and SOP version independently. Do not backdate these new SOP controls to 27 November 2026 merely because the amendment was issued then.

### Verification limitations

The full final Commercial Banks amendment text and the final Local Area Banks text were surfaced through RBI search results, and the RBI press release confirms the six-instrument set and common commencement rule. Search results also surface detailed amendment text for SFB and UCB. A byte-for-byte PDF checksum and paragraph-by-paragraph comparison of all six final instruments is still outstanding; do not claim those checks have been completed. The exact paragraph numbering for records-retention and SOP insertion differs by underlying institution-specific KYC Direction.

No production registry, extraction allow-list, source PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified.
