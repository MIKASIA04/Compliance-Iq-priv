# ComplianceIQ — RBI 2026 suspected money-mule SOP implementation requirements

**Status:** source-derived implementation specification; not application code  
**Research date:** 8 December 2026  
**Scope:** final RBI KYC amendment directions dated 27 November 2026 for six bank classes  
**Authority:** RBI instruments, not this specification; this document is not legal advice.

## 1. Final instruments and commencement

RBI's final amendment set comprises:

| Institution class | Instrument | RBI circular |
|---|---|---|
| Commercial Banks | Commercial Banks – KYC Second Amendment Directions, 2026 | RBI/2026-27/311 |
| Small Finance Banks | Small Finance Banks – KYC Second Amendment Directions, 2026 | RBI/2026-27/312 |
| Local Area Banks | Local Area Banks – KYC Second Amendment Directions, 2026 | RBI/2026-27/313 |
| Regional Rural Banks | Regional Rural Banks – KYC Second Amendment Directions, 2026 | RBI/2026-27/314 |
| Urban Co-operative Banks | UCB – KYC Second Amendment Directions, 2026 | RBI/2026-27/315 |
| Payments Banks | Payments Banks – KYC Amendment Directions, 2026 | RBI/2026-27/316 |

All are dated 27 November 2026. The final default commencement is **1 July 2027**, or an earlier date selected by the individual bank for implementing the SOP. Do not use the draft's proposed 1 April 2027 date.

Primary sources:
- RBI press release: https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=64062
- Commercial Banks final text: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13763&Mode=0
- Local Area Banks final text: https://www.rbi.org.in/scripts/notificationuser.aspx?Id=13765&Mode=0
- RBI November 2026 circular index: https://www.rbi.org.in/scripts/bs_circularindexdisplay.aspx/Scripts/BS_CircularIndexDisplay.aspx

## 2. Important corrections: final text versus September draft

The September 2026 draft is not the final legal text. In particular:

- The draft defined a “Suspected Money Mule Transaction” using a ₹1,000-and-above threshold and other indicators. **Do not implement this as a threshold in the final rules based only on the draft.** The final Commercial Banks text surfaced in RBI's final notification uses “highly suspicious account” and “highly suspicious transaction” definitions instead.
- The draft contained a 1 April 2027 implementation date. The final Directions specify 1 July 2027, or earlier bank-selected implementation.
- The draft's “maximum 60 days” statement must not be imported into the final SOP unless the final instrument text independently confirms it. The final source text reviewed here supports a 30-day authority-response period and release on day 31 in the specified circumstances; a universal 60-day maximum is not established by the final excerpts verified for this specification.

Draft source, for comparison only: https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=5170

## 3. Final Commercial Banks definitions and decision boundary

The final Commercial Banks amendment inserts definitions including:

- **Debit Hold:** not allowing any debit from a bank account, or an amount placed under hold.
- **Highly Suspicious Account:** a money-mule account or a bank account used knowingly or unknowingly to receive, layer or transfer proceeds of a scheduled offence, financial fraud, or transactions involving terrorist financing, where the bank assesses that further action such as a debit hold is required.
- **Highly Suspicious Transaction:** a suspicious transaction where the bank's own assessment considers a debit hold appropriate to prevent further flow of funds/proceeds, or a competent authority directs a debit hold.
- **Money Mule Account:** an account used on behalf of another person, knowingly or unknowingly, to receive, layer or transfer proceeds of a scheduled offence, financial fraud or terrorist-financing transactions.
- **Jurisdictional Police Authority:** the police/cyber-police station routed through NCRP-CFCFRMS, or, where routing is unavailable, the station with jurisdiction over the servicing bank branch/centre.
- **NCRP-CFCFRMS:** National Cybercrime Reporting Portal's Citizen Financial Cyber Fraud Reporting and Management System, operated by I4C under MHA.

The final text expressly states that **all suspicious transactions/accounts are not necessarily highly suspicious**. A bank's own debit-hold decision requires an assessment that the hold would help prevent further flow of funds/proceeds; alternatively, a competent authority may direct it.

Therefore:
- A model risk score is an input to review, not legal authority to freeze an account.
- A generic suspicious-transaction alert must not automatically become a debit hold.
- Account-level holds should not be applied mechanically.
- Bank policy must require high suspicion and appropriately higher-level approval.

## 4. Verified final SOP controls (Commercial Banks; compare other five instruments before reuse)

The final Commercial Banks notification and the final Local Area Banks notification expose the following SOP controls. The complete paragraph-by-paragraph comparison across all six instruments is still pending.

1. The bank must use suitable technological and/or other solutions with objective parameters and safeguards against incorrectly flagging genuine transactions/accounts.
2. On identifying a highly suspicious transaction/account, the bank may place a debit hold on the transaction amount or account as appropriate. Internal policy must require high suspicion and higher-level approval; mechanical account-level holds must be avoided.
3. Notify the account holder promptly: digitally where mobile/email details are on record, otherwise by end of the next working day. Notification includes reasons, removal process, officer contact details, and requests explanation/supporting documents within seven calendar days from the debit-hold date.
4. Examine the customer's explanation and decide promptly, no later than seven calendar days after receipt: remove the hold if satisfied, or continue it and report to the Jurisdictional Police Authority with reasons.
5. If no explanation is received within seven calendar days after notification, continue the hold and report to the Jurisdictional Police Authority with reasons.
6. Promptly notify the account holder of the decision: digitally, otherwise by end of the next working day.
7. After reporting to the Jurisdictional Police Authority, conduct enhanced due diligence (EDD).
8. Comply with statutory directions from competent authorities. Where no direction backed by appropriate statutory provisions specifically requiring continuation is received within 30 days of referral, remove the hold on day 31, subject to the bank being satisfied with EDD; otherwise continue the hold and apply relevant inoperative-account instructions.
9. Designate nodal officers, publish their contact details, acknowledge complaints, resolve them within 30 calendar days and maintain complaint MIS.
10. Maintain records of amounts/accounts under debit hold, hold/release dates, reasons and correspondence with the account holder and jurisdictional police authority for five years from the date of placing the hold.

**Scope caveat:** the full final Commercial Banks text is directly surfaced in RBI's notification search result. The final Local Area Banks notification also exposes the core hold/notification/decision requirements. Do not assume exact paragraph numbering or every provision is identical across the other four directions without reading their full official text.

## 5. Suggested ComplianceIQ workflow boundaries (design proposal, not RBI wording)

Separate the system into these stages:

1. **Detection:** transaction-monitoring and early-warning signals; retain source features and model/rule version.
2. **Analyst assessment:** evidence review, customer profile comparison, linked-account context, rationale and uncertainty.
3. **Highly suspicious classification:** explicit human decision with reasons; distinguish transaction-level from account-level.
4. **Approval:** capture the authorised higher-level approver and approval time before a bank-initiated hold.
5. **Hold event:** record amount/account scope, legal basis (bank assessment or authority instruction), start time and responsible actor.
6. **Customer notification:** channel, timestamp, delivery status, content/template version, deadline for explanation.
7. **Customer response:** documents, received timestamp, analyst assessment and decision deadline.
8. **Police/authority referral:** jurisdictional authority, NCRP-CFCFRMS reference, sent timestamp, evidence and response deadline.
9. **EDD:** checklist, evidence, owner and completion timestamp.
10. **Hold review/release:** reason, statutory direction state, EDD outcome, approval and customer notice.
11. **Complaint management:** nodal officer, acknowledgement and 30-day resolution tracking.
12. **Audit retention:** preserve required event and correspondence records for at least the five-year period stated in the instrument, subject to applicable retention/legal-hold policies.

Never implement a “model score >= threshold -> freeze account” rule. The ML model may support prioritisation and evidence gathering; the bank's authorised assessment and applicable directions control account action.

## 6. Required tests before implementation

- Suspicious alert does not automatically become highly suspicious.
- Model output alone cannot create a debit-hold event.
- Amount-level hold and account-level hold are distinct.
- Account-level hold requires exceptional rationale and higher-level approval.
- Customer notification deadline and seven-calendar-day response deadline are calculated correctly.
- Decision after customer response is no later than seven calendar days after receipt.
- No response by deadline routes to continued hold + police referral, subject to instrument wording.
- Police/competent-authority referral starts a 30-calendar-day response timer.
- Day-31 release path requires no statutory continuation direction and satisfactory EDD.
- A statutory direction requiring continuation prevents automatic release.
- Customer notification of decision/release is recorded.
- Complaint acknowledgement and 30-calendar-day resolution SLA are tracked.
- Five-year retention metadata is recorded.
- Historical records are immutable/auditable; release does not erase the original hold.
- Bank-specific early implementation date is supported; default date remains 1 July 2027.

## 7. Outstanding source work

Before implementation:
- Retrieve and preserve all six final amendment texts and compute SHA-256 checksums.
- Compare each with its consolidated 2025 direction and previous-version history.
- Produce a six-column paragraph-level diff; capture exact commencement and any entity-specific differences.
- Verify all exact definitions, SOP steps, retention paragraph numbers and exceptions for SFB, Payments Banks, LABs, RRBs and UCBs.
- Confirm bank-specific early-adoption representation and source evidence.
- Only then update canonical registry, corpus, tests and paper.

No production registry, extraction allow-list, source PDF corpus, ChromaDB, Neo4j, IFCB-10K, frozen model artifact or frontend source is modified by this specification.
