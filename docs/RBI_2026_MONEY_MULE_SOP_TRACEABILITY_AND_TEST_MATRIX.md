# ComplianceIQ — RBI 2026 money-mule SOP test and traceability matrix

**Status:** implementation acceptance criteria; no production code changes  
**Date:** 8 December 2026  
**Companion:** `docs/RBI_2026_MONEY_MULE_SOP_IMPLEMENTATION_SPEC.md`

## 1. Source-backed requirements and precise clock starts

The final RBI Commercial Banks amendment text and the final Local Area Banks amendment text support the following workflow sequence. The official notification descriptions confirm the same six institution-specific amendment instruments and default commencement date. Exact paragraph numbering and all institution-specific differences remain subject to full-document comparison.

| ID | Requirement | Trigger / clock start | Deadline / outcome | Source status |
|---|---|---|---|---|
| R01 | Use objective parameters and suitable technology/other solutions; mitigate erroneous identification of genuine accounts/transactions | Ongoing monitoring | Document safeguards and review false-positive outcomes | Final CB and LAB text surfaced |
| R02 | Debit hold may be placed on transaction amount or account; high degree of suspicion and appropriately higher-level approval required; avoid mechanical account-level holds | Bank identifies highly suspicious transaction/account | Approval precedes bank-initiated hold | Final CB and LAB text surfaced |
| R03 | Notify account holder with reasons, removal process, officer contact details and request explanation/documents | Debit hold placed | Prompt digital notification where mobile/email is on record; otherwise by EOD next working day; customer explanation due within 7 calendar days from debit-hold date | Final CB and LAB text surfaced |
| R04 | Examine explanation/documents and decide remove vs continue+refer | Explanation received | Promptly and no later than 7 calendar days from receipt | Final CB and LAB text surfaced |
| R05 | If no explanation arrives, continue hold and refer with reasons | Notification sent | If no explanation within 7 calendar days from notifying customer | Final CB and LAB text surfaced |
| R06 | Notify customer of remove/continue decision | Decision made | Prompt digital notification; otherwise by EOD next working day | Final CB and LAB text surfaced |
| R07 | Conduct EDD | Report to Jurisdictional Police Authority | EDD of the account | Final CB and LAB text surfaced |
| R08 | Comply with statutory directions from police/competent authority/court/tribunal | Valid direction received | Comply; notify customer promptly digitally or by EOD next working day otherwise | Final CB and LAB text surfaced |
| R09 | If no valid direction specifically requiring continuation is received, remove hold on day 31, subject to satisfactory EDD; otherwise continue and apply relevant inoperative-account instructions | Referral to authority | 30 calendar days from referral; action on 31st day | Final CB and LAB text surfaced |
| R10 | Notify customer of removal or continuation after 30-day review | Day-31 outcome | Prompt digital notice; otherwise by EOD next working day | Final CB and LAB text surfaced |
| R11 | Designate nodal officers, publish contact details, acknowledge and resolve complaints, maintain MIS | Complaint received | Acknowledge on receipt; resolve within 30 calendar days | Final CB and LAB text surfaced |
| R12 | Retain debit-hold amount/account, dates, reasons and correspondence | Hold placed | Five years from date of hold | Final CB text surfaced; verify exact text/paragraph in all six |
| R13 | Effective date | Individual bank adoption | 1 July 2027 by default, or earlier date chosen by bank | RBI press release and individual direction text |

**Clock separation is essential:**
- Customer explanation deadline: seven calendar days from the date of debit hold.
- No-response branch: seven calendar days from notifying the customer.
- Bank decision after receiving explanation: seven calendar days from receipt of explanation.
- Authority response window: 30 calendar days from referral; conditional release on day 31.
- Complaint resolution: 30 calendar days from complaint receipt.

Do not collapse these into one generic “7-day timer”.

Primary source excerpts:
- Commercial Banks final direction: https://rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13763
- Local Area Banks final direction: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13765&Mode=0
- Payments Banks final direction: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13768&Mode=0
- Small Finance Banks final direction: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13764&Mode=0
- RBI press release: https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64062

## 2. Six-instrument comparison status

| Instrument | Identifier | Common SOP objective confirmed | Full detailed clause comparison |
|---|---|---|---|
| Commercial Banks | RBI/2026-27/311 | Yes | Core SOP text surfaced; primary detailed baseline |
| Small Finance Banks | RBI/2026-27/312 | Yes | Full paragraph-level comparison pending |
| Local Area Banks | RBI/2026-27/313 | Yes | Core SOP text surfaced; exact differences pending |
| Regional Rural Banks | RBI/2026-27/314 | Yes | Full paragraph-level comparison pending |
| Urban Co-operative Banks | RBI/2026-27/315 | Yes | Full paragraph-level comparison pending |
| Payments Banks | RBI/2026-27/316 | Yes | Core SOP excerpts surfaced; full paragraph-level comparison pending |

The RBI press release confirms all six instruments and their commencement rule. Search-result excerpts from the Commercial Banks, LAB and Payments Banks documents show materially similar core workflow language. That is not a substitute for comparing the full texts of all six.

## 3. State machine proposal

This is an engineering proposal derived from the regulatory workflow, not a statutory taxonomy.

```text
ALERTED
  -> UNDER_REVIEW
  -> HIGHLY_SUSPICIOUS_ASSESSED
  -> PENDING_APPROVAL
  -> HOLD_ACTIVE
  -> CUSTOMER_NOTIFIED
  -> AWAITING_CUSTOMER_EXPLANATION
       -> EXPLANATION_RECEIVED
            -> DECISION_PENDING
                 -> HOLD_RELEASED
                 -> HOLD_CONTINUED_AND_REFERRED
       -> NO_EXPLANATION_WITHIN_WINDOW
            -> HOLD_CONTINUED_AND_REFERRED
  -> EDD_IN_PROGRESS
  -> AUTHORITY_RESPONSE_WINDOW
       -> VALID_CONTINUATION_DIRECTION
            -> HOLD_CONTINUES
       -> NO_CONTINUATION_DIRECTION_BY_DAY_30
            -> EDD_SATISFACTORY -> HOLD_RELEASED_ON_DAY_31
            -> EDD_NOT_SATISFACTORY -> HOLD_CONTINUES_AND_INOPERATIVE_ACCOUNT_RULES
  -> CUSTOMER_NOTIFIED_OF_OUTCOME
  -> CLOSED_OR_CONTINUING_UNDER_VALID_DIRECTION
```

A separate authority-directed hold path must be supported: a valid competent-authority instruction is not the same as a bank-initiated hold approved through the bank's own SOP.

## 4. Acceptance tests

### Detection and decision governance
- AT01: ordinary suspicious alert cannot directly transition to `HOLD_ACTIVE`.
- AT02: model output alone cannot create or approve a hold.
- AT03: a hold requires a high-suspicion rationale and authorised higher-level approval.
- AT04: amount hold and account-level hold are separate scopes.
- AT05: account-level hold records why amount-level hold was insufficient and captures approval.
- AT06: false-positive safeguards and analyst override/review are auditable.

### Customer notice and explanation
- AT07: digital notification is due promptly when a mobile/email address is on record.
- AT08: non-digital notification deadline is EOD of next working day.
- AT09: notice contains reasons, removal process, concerned officer contact details and explanation/document request.
- AT10: explanation due date is calculated from hold date, not notification delivery date.
- AT11: no-response decision branch is calculated from notification date.
- AT12: receipt of an explanation starts a separate seven-calendar-day decision clock.
- AT13: every decision and its customer notification are timestamped.

### Authority referral, EDD and release
- AT14: continuation-and-referral requires documented reasons.
- AT15: referral records the jurisdictional police authority, channel/reference and sent timestamp.
- AT16: referral timestamp starts the 30-calendar-day authority window.
- AT17: only a direction issued under relevant/appropriate statutory provisions and specifically requiring continuation blocks the conditional day-31 release path.
- AT18: no qualifying direction + satisfactory EDD permits release on day 31.
- AT19: no qualifying direction + unsatisfactory EDD does not auto-release; apply the relevant inoperative-account instructions.
- AT20: valid direction received at any point is complied with and customer notification is recorded.
- AT21: release never deletes the original hold event or supporting evidence.

### Complaints, audit and retention
- AT22: nodal officer assignment and published contact details are versioned.
- AT23: complaint acknowledgement timestamp is recorded on receipt.
- AT24: complaint resolution SLA is 30 calendar days.
- AT25: complaint MIS captures status, owner, due date and resolution.
- AT26: hold record captures amount/account scope, start/release dates, reason, correspondence and responsible actors.
- AT27: retention clock starts on hold placement and is at least five years, subject to other applicable obligations.
- AT28: all transitions are append-only/auditable; correction uses a compensating event, not destructive update.
- AT29: bank-specific early adoption date is recorded with source/evidence and is not assumed for other banks.
- AT30: default activation remains 1 July 2027 when no earlier bank adoption is evidenced.

## 5. Required event fields (engineering proposal)

Every workflow event should include:
- `event_id`, `case_id`, `event_type`, `occurred_at`, `recorded_at`, `actor_id`, `actor_role`
- `institution_type`, `bank_policy_version`, `regulatory_instrument_id`, `regulatory_version`
- `account_reference_token` (avoid unnecessary raw account numbers), `transaction_reference` where relevant
- `decision_reason`, `evidence_refs`, `model_version`, `rule_version` where relevant
- `hold_scope` (amount/account), `hold_amount`, `approval_ref`, `authority_direction_ref`
- `customer_notice_channel`, `notice_sent_at`, `notice_delivery_status`
- `explanation_received_at`, `referral_sent_at`, `edd_status`, `edd_completed_at`
- `next_deadline_at`, `deadline_basis`, `release_reason`, `retention_until`

Do not store full sensitive documents in generic audit rows; store access-controlled evidence references and integrity hashes. Define access controls and retention under the institution's policy and applicable law before production use.

## 6. Explicit non-goals

This specification does not authorise:
- Automatic debit holds from a model score.
- A universal rupee threshold imported from the September 2026 draft.
- Extending this bank-specific SOP to NBFCs, AIFIs or ARCs without a corresponding applicable instrument.
- Assuming the exact same paragraph numbering/wording across all six institutions.
- Treating the five-year retention rule as a complete data-retention policy for all other personal data.
- Implementing the SOP before the relevant bank's effective/adoption date.

## 7. Source gaps blocking production implementation

1. Obtain all six complete official amendment texts and calculate SHA-256 hashes.
2. Compare definitions, SOP steps, footnotes, Responsible Business Conduct cross-references and retention clauses line by line.
3. Verify the precise five-year record set and paragraph number for each instrument.
4. Verify exact bank-specific early-adoption mechanics and how adoption is evidenced.
5. Have institution-specific compliance/legal owners approve policy mapping before production deployment.

Until those gaps close, this matrix is a development/test plan, not a production legal ruleset.


## Addendum — all six final RBI primary notifications located (8 December 2026)

The official RBI notification/circular search now returns primary RBI pages for all six final instruments. This confirms the instrument identities, dates and default commencement uniformly. It does **not** complete the detailed paragraph-by-paragraph comparison.

| Institution | RBI identifier | Official RBI source |
|---|---|---|
| Commercial Banks | RBI/2026-27/311; DoR.AML.REC.No.263/14-01-001/2026-27 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13763&Mode=0 |
| Small Finance Banks | RBI/2026-27/312; DoR.AML.REC.No.267/14-01-001/2026-27 | https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=13764&Mode=0&fn=2 |
| Local Area Banks | RBI/2026-27/313; DoR.AML.REC.No.264/14-01-001/2026-27 | https://rbi.org.in/scripts/NotificationUser.aspx?Id=13765&Mode=0 |
| Regional Rural Banks | RBI/2026-27/314; DoR.AML.REC.No.265/14-01-001/2026-27 | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13766&Mode=0 |
| Urban Co-operative Banks | RBI/2026-27/315; DoR.AML.REC.No.268/14-01-001/2026-27 | https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13767&Mode=0 |
| Payments Banks | RBI/2026-27/316; DoR.AML.REC.No.266/14-01-001/2026-27 | https://www.rbi.org.in/scripts/notificationuser.aspx?Id=13768&Mode=0 |

RBI's press release lists all six and states the common commencement rule: 1 July 2027 or an earlier date the individual bank decides to implement the SOP. This is not an assumed date from the draft.

### Cross-instrument content confirmed in RBI primary excerpts

- The Commercial Banks, SFB, LAB, RRB, UCB and Payments Banks notification descriptions all state the same policy objective: identify highly suspicious transactions/accounts, including money mule activity, cyber-enabled and other financial fraud, and terrorist-financing-related transactions, while protecting genuine customers; put in place a time-bound SOP including debit holds.
- Full or substantial operative SOP excerpts are surfaced in RBI primary search results for Commercial Banks, LAB, RRB, UCB and Payments Banks. UCB and RRB excerpts expressly show the higher-level approval requirement, avoidance of mechanical account-level holds, seven-day customer explanation/decision windows, 30-day authority-response period, conditional day-31 release, EDD and complaint redressal requirements.
- SFB primary page confirms the final instrument identity, common purpose and commencement; its full detailed text still needs a structured extraction and comparison before asserting identical operative wording.

### Remaining comparison gap

Do not mark the six-way legal diff complete yet. Still required:

1. Download each primary RBI notification file (or capture its complete HTML body) and preserve the exact source artifact.
2. Compute SHA-256 for each downloaded artifact.
3. Compare each instrument's inserted definitions and SOP paragraphs against the matching consolidated 2025 KYC Direction.
4. Record paragraph numbering, retention provision, cross-references to the institution-specific Responsible Business Conduct Directions, and any differences in the day-31/inoperative-account provision.
5. Confirm the bank-specific early adoption process and evidence model with the actual instrument wording.

No application code, registry, production corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was changed by this addendum.


## Addendum — paragraph-number mapping and institution-specific differences (8 December 2026)

A further pass over the full RBI notification excerpts establishes that the six directions do **not** all use the same paragraph numbers. Do not encode a single global paragraph reference in the registry or citation layer.

| Institution | Definitions inserted | Five-year debit-hold record provision | SOP paragraph | Evidence status |
|---|---:|---:|---:|---|
| Commercial Banks | Paragraph 5(2) | Paragraph 50(1A) | Paragraph 67 | RBI final notification excerpt identifies definitions and paragraph 50; SOP paragraph 67 follows from the paragraph 68 transition clause; full-text paragraph locator should be captured from preserved source |
| Small Finance Banks | Paragraph 5(2) | Paragraph 50(1A) | Paragraph 68 | RBI final notification explicitly identifies paragraph 5, paragraph 50 and paragraph 68 |
| Local Area Banks | Paragraph 4(2) | Paragraph 49(1A) | Paragraph 67 | RBI final notification explicitly identifies paragraph 4, paragraph 49 and paragraph 67 |
| Regional Rural Banks | Paragraph 4(2) | Paragraph 49(1A) | Paragraph 67 | RBI final notification excerpt identifies paragraph 4 and paragraph 49; paragraph 67 should be confirmed from complete text before final sign-off |
| Urban Co-operative Banks | Paragraph 4(2) | Paragraph 49(1A) | Paragraph 67 | RBI final notification explicitly identifies paragraph 49 and paragraph 67; definition insertion locator is paragraph 4(2) in the surfaced excerpt |
| Payments Banks | Paragraph 5(2) | Paragraph 49(1A) | Paragraph 67 | RBI final notification explicitly identifies paragraph 5, paragraph 49 and paragraph 67 |

**Correction to generic wording in the companion spec:** the exact paragraph numbers differ by institution. The specification must cite each entity's own direction. The SFB and Commercial Banks directions use paragraph 50 for the five-year record provision; LAB, RRB, UCB and Payments Banks use paragraph 49. The SFB SOP is paragraph 68; the other five are paragraph 67, subject to the RRB full-text locator check noted above.

### Source-derived detail confirmed in the latest review

- The final SFB amendment defines “Highly Suspicious account” as a money-mule account or an account used on one's own behalf, knowingly or unknowingly, to receive/layer/transfer proceeds of a scheduled offence, financial fraud or terrorist-financing transaction. It explicitly explains that not all suspicious accounts are highly suspicious; the debit hold is linked to the bank's assessment that it would prevent further flow of proceeds or to a direction from a competent authority.
- The final UCB amendment inserts the five-year hold-record provision in paragraph 49(1A) and substitutes paragraph 67 with the SOP.
- The final LAB amendment inserts the five-year hold-record provision in paragraph 49(1A) and substitutes paragraph 67 with the SOP.
- The final Payments Banks amendment inserts the five-year hold-record provision in paragraph 49(1A) and substitutes paragraph 67 with the SOP; the 30-day referral response period and conditional day-31 outcome are explicit in the final text.
- The final RRB amendment is confirmed as RBI/2026-27/314; its detailed paragraph locators remain to be captured from the complete RBI text, not inferred solely from the parallel instruments.
- The final Commercial Banks direction has an additional provision permitting banks to review debit holds already placed before the SOP and apply the SOP suitably for operational consistency. This should be recorded as a transition/legacy-case review provision, not as a separate detection rule.

Primary RBI sources:
- Commercial Banks: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13763&Mode=0
- Small Finance Banks: https://rbi.org.in/scripts/FS_Notification.aspx?Id=13764&Mode=2
- Local Area Banks: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13765&Mode=0
- Regional Rural Banks: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13766&Mode=0
- Urban Co-operative Banks: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13767&Mode=0
- Payments Banks: https://rbi.org.in/scripts/NotificationUser.aspx?Id=13768&Mode=0

### Engineering consequence

The regulatory metadata should store paragraph-level citations per institution and per version, for example `definitions_paragraph`, `record_retention_paragraph`, `sop_paragraph`, and `transition_clause_paragraph`. The SOP workflow itself can share a common implementation only after a field-by-field legal comparison confirms equivalent wording. The citation resolver must render the institution-specific paragraph number, not a generic “KYC Directions paragraph 67”.

No production registry, extraction allow-list, source PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified.


## Addendum — RRB full amendment text verified (8 December 2026)

The complete RBI index text for the Regional Rural Banks Second Amendment Directions, 2026 is now available in the official RBI search result. This resolves the earlier RRB locator uncertainty.

**Verified RRB references:**
- Instrument: Reserve Bank of India (Regional Rural Banks – Know Your Customer) Second Amendment Directions, 2026.
- Identifier: RBI/2026-27/314; DoR.AML.REC.No.265/14-01-001/2026-27.
- Issued: 27 November 2026.
- Commencement: 1 July 2027, or earlier date the bank may decide to implement the SOP.
- Definitions inserted into paragraph 4(2): Debit Hold after clause (vi); Highly Suspicious Account and Highly Suspicious Transaction after clause (vii); Jurisdictional Police Authority after clause (viii); Money Mule Account and NCRP-CFCFRMS after clause (ix).
- Five-year hold-record provision: paragraph 49(1A), inserted after paragraph 49(1).
- SOP: paragraph 67 is substituted in full.
- Existing-hold transition footnote: banks may review accounts where debit holds were already placed before the SOP and apply the SOP suitably for consistency.

The complete RRB SOP text confirms the same core workflow recorded in the matrix: objective parameters and false-positive safeguards; high suspicion and appropriately higher-level approval; avoidance of mechanical account-level holds; prompt customer notice; seven-calendar-day explanation window from debit-hold date; decision within seven calendar days after explanation receipt; no-response continuation and police referral; EDD; compliance with statutory directions; 30-calendar-day authority response period and conditional day-31 release; nodal officers, complaint acknowledgement, 30-calendar-day resolution and complaint MIS.

It also confirms an institution-specific cross-reference: if the hold continues after the 30-day authority window because EDD is unsatisfactory, the extant inoperative-account instructions under the **Reserve Bank of India (Regional Rural Banks – Responsible Business Conduct) Directions, 2025** apply. The workflow should therefore preserve the institution-specific Responsible Business Conduct cross-reference rather than hard-coding the Commercial Banks equivalent.

Primary RBI sources:
- RRB final amendment: https://rbi.org.in/SCRIPTs/BS_CircularIndexDisplay.aspx?Id=13766
- Consolidated RRB KYC Directions (updated 27 November 2026): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13040

**Matrix correction:** the RRB row is now verified as definitions paragraph 4(2), record-retention paragraph 49(1A), and SOP paragraph 67. The previous “pending full-text locator check” qualification can be closed. The six-way comparison is still not complete because the complete texts of all other five instruments have not yet been preserved and compared line by line.

No production registry, extraction mapping, source PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified.


## Addendum — Small Finance Banks final text and paragraph map verified (8 December 2026)

The full RBI notification search result for the Small Finance Banks Second Amendment Directions, 2026 exposes the operative insertion and replacement clauses. This closes the paragraph-locator gap for SFB.

**Verified SFB references:**
- Instrument: Reserve Bank of India (Small Finance Banks – Know Your Customer) Second Amendment Directions, 2026.
- Identifier: RBI/2026-27/312; DoR.AML.REC.No.267/14-01-001/2026-27.
- Issued: 27 November 2026.
- Commencement: 1 July 2027, or earlier date the bank may decide to implement the SOP.
- Definitions: paragraph 5(2), inserted after clauses (vi) and (vii); the inserted clauses include Debit Hold, Highly Suspicious Account/Transaction, Jurisdictional Police Authority, Money Mule Account and NCRP-CFCFRMS.
- Five-year hold-record provision: paragraph 50(1A), inserted after paragraph 50(1).
- SOP: paragraph 68 substituted in full.
- Existing-hold transition: the RBI consolidated SFB KYC page footnote says banks may review accounts where debit holds were placed before the SOP and adhere to the SOP suitably for operational consistency.

The SFB paragraph 68 text confirms:
- Objective parameters and suitable technological/other solutions, with safeguards against erroneously identifying genuine accounts/transactions.
- Debit hold on transaction amount or account as appropriate, based on a high degree of suspicion, with appropriately higher-level approval; mechanical account-level holds are to be avoided.
- Customer notice promptly in digital mode where contact details are on record, otherwise by end of next working day; reasons, removal process, officer contact and explanation/documents request are included.
- Seven calendar days for customer explanation from the debit-hold date; decision within seven calendar days after receipt of explanation.
- If no explanation is received within seven calendar days after notification, continue hold and report to jurisdictional police authority with reasons.
- EDD after reporting; statutory directions from competent authorities must be followed.
- If no qualifying direction specifically requiring continuation is received within 30 calendar days from referral, remove hold on day 31 if EDD is satisfactory; otherwise continue hold and apply the extant inoperative-account instructions under the **Small Finance Banks – Responsible Business Conduct Directions, 2025**.
- Prompt customer notice of release/continuation; designated nodal officers, published contact details, complaint acknowledgement and resolution within 30 calendar days, plus complaint MIS.
- Five-year recordkeeping in paragraph 50(1A) covers amounts/accounts on debit hold, placement/release dates, reasons and correspondence with account holder and jurisdictional police authority.

Primary RBI sources:
- SFB final amendment: https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13764&Mode=0
- RBI consolidated SFB KYC Directions (updated 27 November 2026): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13109

### Matrix correction

The SFB row is verified as definitions paragraph 5(2), five-year record paragraph 50(1A), and SOP paragraph 68. Its inoperative-account cross-reference is institution-specific to the SFB Responsible Business Conduct Directions, 2025. Do not substitute the Commercial Banks or RRB cross-reference.

**Six-way comparison status:** SFB and RRB paragraph locators are now verified; detailed source-preservation and comparison for all six is still outstanding. The RBI notification search excerpts provide operative text but do not replace retaining each complete official source artifact and calculating its SHA-256 checksum.

No production registry, extraction mapping, source PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifacts or frontend source was modified.
