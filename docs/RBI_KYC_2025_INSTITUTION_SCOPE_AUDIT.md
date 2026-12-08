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
