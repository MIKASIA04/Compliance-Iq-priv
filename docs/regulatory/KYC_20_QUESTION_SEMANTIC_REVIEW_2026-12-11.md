# KYC K01–K20 question and anchor semantic review

**Date:** 11 December 2026  
**Scope:** `Backend/data/eval/make_questions.py`, K01–K20 only.  
**Purpose:** inspect the wording and coverage of the existing question/anchor pairs before they are used as gold labels in a retrieval evaluation.

## Status and limits

This is an offline question-design review, not a legal opinion or human compliance sign-off. The review compares the checked-in question strings and lexical anchors with the identified Commercial Banks KYC Directions 2025 provision map. It does not assert that the source corpus has correct edition metadata or that live retrieval returned the right passage.

**Critical corpus limitation:** `make_questions.py` maps both `rbi_kyc_2016` and `rbi_kyc_2025` to the same generic chunk-source alias, `rbikycmasterdirection`. The prior triage report records all 40 KYC comparator records as version-ambiguous. Therefore, even a successful phrase-presence check cannot establish that a KYC phrase came from the intended 2016 or 2025 edition. Do not report KYC temporal retrieval accuracy until edition-specific chunk provenance is repaired in a separately authorised corpus change.

## Per-question review

| ID | Existing question focus | Review finding | Recommended evaluation treatment |
|---|---|---|---|
| K01 | Define V-CIP | Definition question is appropriately scoped. A one-phrase match is insufficient: answer should preserve the authorised-official, live audio-visual, identity-document, liveness/consent and audit-trail elements required by the full definition/process. | Keep question; score answer completeness against full definition and process, not phrase hit. |
| K02 | Beneficial owner where customer is a company | Question is clear, but current anchor excerpt begins the definition and does not encode all ownership/control tests. | Require the >10% ownership/control threshold and control-through-other-means explanation; include senior managing official fallback only where applicable under the full clause. |
| K03 | Beneficial owner where customer is a partnership firm | Question is clear; anchor only captures the >10% capital/profits threshold phrase. | Require identification of natural person(s), >10% capital/profits entitlement and control-through-other-means limb. |
| K04 | Beneficial owner of unincorporated association/body of individuals | Question is clear; anchor only captures the >15% threshold phrase. | Require identification of natural person(s), >15% property/capital/profits and the relevant fallback where no natural person is identified. |
| K05 | Requirements for opening PEP accounts | Question is clear but the anchor is a generic option-to-establish phrase, not the operative safeguards. | Gold answer must include risk-management systems, source of funds/wealth, senior-management approval and enhanced ongoing monitoring; cover family members/close associates where the clause applies. |
| K06 | Principal Officer definition | Question is clear. Current anchor is a paraphrase rather than a verbatim source string. | Use exact source quotation or store an explicit normalised/paraphrase mapping; gold answer should retain management-level nomination and Rule 8 reporting responsibility. |
| K07 | Designated Director definition | Question is clear. Anchor paraphrases the bank-specific wording. | Preserve the statutory/board-authorisation detail in the definition; do not score a generic “compliance officer” answer as sufficient. |
| K08 | Shell-bank correspondent relationship | Wording is now explicitly scoped to a Commercial Bank. | Current question is aligned; score paragraph 73(7) separately from the adjacent respondent-bank control in 73(8). |
| K09 | Low-risk periodic KYC interval | Question is clear. Current anchor phrase contains both medium- and low-risk intervals. | Gold answer: at least once in every 10 years for low-risk customers, measured from account opening/last KYC update, subject to the full clause and applicable transitional text. Do not treat the temporary 30 June 2026 accommodation as an ongoing extension after that date. |
| K10 | Monitoring accounts of marketing firms | Question is understandable but “marketing firms” should be tied to the actual clause wording and explanation. | Gold answer should state close monitoring and the associated indicators/explanation; avoid broadening it into a rule for every marketing business without context. |
| K11 | Non-face-to-face customer definition | Question is clear. | Preserve both alternatives in the definition: no visit to branch/offices and no meeting with bank officials. |
| K12 | Walk-in customer definition | Question is clear. | Require both absence of an account-based relationship and undertaking a transaction with the bank. |
| K13 | When UCIC must be allotted | Question is broadly clear but the current anchor only states allotment while entering new relationships with individual customers. | Gold answer must reflect the full customer categories and paragraph 71 exception/option for walk-in or occasional customers; avoid an overbroad “every transaction” interpretation. |
| K14 | Correspondent banking definition | Question is clear. | Retain the correspondent-to-respondent service relationship and examples where needed; distinguish the definition from controls on correspondent accounts. |
| K15 | Section 12A WMD Act freeze order | Wording is now explicitly scoped to a Commercial Bank and identifies the CNO order. | Current question is aligned; preserve the no-delay action and distinguish paragraph 57(8) from bank-initiated prevention under 57(7). |
| K16 | Small accounts | Question is too broad if the expected answer is only a cross-reference. | Ask for the definition and principal operating limits, or split into two questions. Gold answer should cover the paragraph 28 requirements, not merely say “see paragraph 28”. |
| K17 | Batch transfer definition | Question is clear. | Preserve the multiple individual wire transfers, same financial institution(s), and potentially different persons aspects of the definition. |
| K18 | CKYCR definition | Question uses the common name but should explicitly expand the acronym. | Gold answer should identify the Central KYC Records Registry and its receive/store/safeguard/retrieve functions under the Rules. |
| K19 | Ultimate CDD/EDD responsibility on third-party reliance | Question is clear. | Score the ultimate bank responsibility together with the conditions on third-party reliance in paragraphs 22(1)–(4); do not treat the isolated sentence as the entire rule. |
| K20 | High-risk periodic KYC interval | The question has been narrowed to ask only the minimum interval for high-risk customers. | Use the high-risk two-year interval; retain medium-/low-risk intervals only as labelled context, not as the answer to this question. |

## Recommended wording changes (do not silently alter the benchmark)

The following question-quality corrections have been applied to the working generator branch as a proposed revised set; they are not merged into the frozen benchmark:

- **K08:** now says “Commercial Bank” to match the source scope.
- **K15:** now says “Commercial Bank” and names the CNO order.
- **K16:** either ask for the definition plus operational limits or split the question; a bare paragraph cross-reference is not a meaningful answer.
- **K20:** now asks only for the minimum periodic KYC updation interval for high-risk customers.

Do not change the original questions or gold answers in place without versioning the evaluation set. Preserve the original 57-question evaluation protocol and record any revised questions as a new version with a documented mapping.

## Evaluation design consequences

1. Keep lexical phrase presence as a diagnostic only.
2. Require each KYC gold record to include instrument ID, exact edition/version, institution type, effective/as-of date, paragraph, page, expected evidence span, required answer elements and known exclusions.
3. Score passage retrieval separately from answer completeness. For definition questions, a passage that contains only the threshold or opening words should not count as a complete evidence hit.
4. Score temporal correctness separately from topical relevance. A generic source label shared by 2016 and 2025 cannot support an edition-correct score.
5. Freeze the revised question set and gold evidence before running flat-vs-graph retrieval; use identical source snapshots and top-k settings for both.
6. Keep human legal/semantic review as a separately recorded label. Automated phrase checks cannot supply it.

## Current disposition

- 20 question strings inspected from the checked-in generator.
- K08, K15 and K20 wording risks have been corrected in the proposed generator; K16 remains a material answer-scope issue because its anchor is only a paragraph cross-reference.
- Multiple anchors need richer gold-answer criteria even where the question itself is acceptable.
- No benchmark question, source corpus, registry, graph, vector collection, dataset or model was changed.
- Human legal/semantic review remains pending.


## Follow-up source-text verification addendum — 11 December 2026

The separate Commercial Banks KYC source audit now records targeted current-RBI-text checks for K08, K09, K10, K12, K13, K15, K17 and K20, in addition to the five earlier targeted checks. See `COMMERCIAL_BANKS_KYC_2025_20_ANCHOR_VALIDATION_2026-12-11.md` for the provision-specific text and caveats.

### Confirmed source-context requirements

- **K08:** Paragraph 73(7) is the bank's prohibition on entering/continuing a correspondent relationship with a shell bank. Paragraph 73(8) is a separate respondent-bank account-use prohibition. Keep them distinct.
- **K09:** Paragraph 42(1) gives the low-risk 10-year baseline. Paragraph 42(2)'s temporary accommodation is conditional and depends on the due date; do not describe it as universally expiring on 30 June 2026.
- **K10:** Paragraph 41(2) specifically highlights marketing-firm accounts, particularly MLM companies, and the explanation adds risk indicators. The question should not be generalized to every marketing business.
- **K12:** A walk-in customer has no account-based relationship but undertakes a transaction with the bank. Both elements are required.
- **K13:** Paragraph 70 UCIC requirements must be read with paragraph 71's option concerning walk-in/occasional customers and frequent-customer identification.
- **K15:** Paragraph 57(8) is the bank's response to a Section 12A order received from the CNO; paragraph 57(7) is a separate bank-initiated preventive action.
- **K17:** Paragraph 74(1)(ii) uses the single-originator/batch-file formulation for multiple cross-border wire transfers. The short anchor must not replace the full definition.
- **K20:** Paragraph 42(1) distinguishes high-risk (two years), medium-risk (eight years) and low-risk (ten years). The gold answer must state only the interval asked, with the relevant baseline context.

### K07 correction

The Designated Director **definition** is in Chapter I, paragraph 5(1)(vii). Chapter X, paragraph 14(1)–(3) concerns designation, Board nomination, FIU-IND notification and restrictions. The source audit has been corrected to separate the definition from the operative designation requirements.

### Current status

- 13/20 anchors have targeted source-text/context checks recorded (five earlier checks plus the eight listed above).
- Seven anchors still need targeted full-text/context work.
- The full 20-question semantic review remains preliminary desk review. Human legal/semantic sign-off is still pending.
- The generic KYC source label in the live corpus still prevents reliable 2016-vs-2025 version attribution. No corpus repair or rebuild was performed.
- No benchmark questions or gold answers were edited in place; suggested wording changes remain proposals for a separately versioned evaluation set.


## Proposed-generator sync — 11 December 2026

The working question generator now reflects the Commercial Banks-only scope for K08 and K15 and the narrowed high-risk-only wording for K20. These are proposed revisions on the draft branch, not changes to the frozen benchmark on main. Structural regression tests assert the K08/K15 scope and K09/K20 interval separation.

K16 remains unresolved at answer-evidence level: its current question asks what small accounts are, but the stored lexical anchor only points to paragraph 28. The proposed gold rubric expects the definition and operational limits (including balance, credit, withdrawal and time limits). Do not mark K16 answer-evidence complete until the exact current paragraph 28 text is preserved in the offline source snapshot and a complete evidence span is recorded.
