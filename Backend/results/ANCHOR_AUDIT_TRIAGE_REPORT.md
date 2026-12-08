# ComplianceIQ anchor-audit triage report

**Run:** GitHub Actions run 48020111831  
**Commit audited:** 3d1cbe0e6d284d434bffcbda86f555983ead5e00  
**Scope:** 51 primary questions (20 KYC, 15 PMLA, 16 DPDP) and 20 historical KYC comparator strings, producing 71 anchor records.

## Automated outcome

| Automated status | Records |
|---|---:|
| Exact-match heuristic pass | 25 |
| Version-ambiguous match | 21 |
| Anchor not found | 17 |
| Version-ambiguous review | 6 |
| Low question-overlap review | 2 |
| **Total** | **71** |

There are 54 normalized exact-phrase matches (25 heuristic passes plus 21 version-ambiguous matches plus 6 version-ambiguous reviews plus 2 low-overlap matches). This is a phrase-presence count, not an accuracy score.

## Records not found in the mapped source chunks

The following anchors did not match the source text using normalized exact phrase matching:

| ID | Family | Role | Anchor |
|---|---|---|---|
| K01 | KYC | Current | an alternative method by which an authorised official of the bank conducts customer identification with facial recognition |
| K06 | KYC | Current | means a bank's nominated officer at the management level, responsible for furnishing information as per rule 8 of the Rules |
| K07 | KYC | Current | means a person whom the bank designates to ensure overall compliance with the obligations imposed under chapter IV |
| K08 | KYC | Superseded | shall not be entered into or continued with a shell bank |
| K08 | KYC | Current | enter into or continue a correspondent relationship with a shell bank |
| K09 | KYC | Current | once in every eight years for medium risk customers and once in every 10 years for low risk customers |
| K10 | KYC | Current | The bank shall closely monitor the transactions in accounts of marketing firms |
| K11 | KYC | Current | means customers who open accounts without visiting the branch / offices of the bank or meeting the officials |
| K12 | KYC | Current | means a person who does not have an account based relationship with the bank, but undertakes transactions with the bank |
| K13 | KYC | Current | The bank shall allot Unique Customer Identification Code (UCIC) while entering into new relationships with individual customers |
| K15 | KYC | Current | receives an order to freeze assets under section 12A from the CNO, the bank shall, without delay, take necessary action |
| K16 | KYC | Current | small accounts referred to in paragraph 28 of Chapter VI |
| K19 | KYC | Current | The bank will have the ultimate responsibility for customer due diligence and undertaking enhanced due diligence measures |
| P01 | PMLA | Direct | process or activity connected with the proceeds of crime including its concealment, possession, acquisition or use and projecting or claiming it as untainted property |
| P05 | PMLA | Direct | the Central Government shall, by notification, appoint an Adjudicating Authority |
| P09 | PMLA | Direct | no person accused of an offence under this Act shall be released on bail or on his own bond unless |
| D02 | DPDP | Direct | data principal means the individual to whom the personal data relates |

**Interpretation:** a not-found record means only that this exact normalized phrase was not found in chunks assigned to the mapped source label. It may reflect wording differences, chunking/extraction differences, a wrong or incomplete anchor, or a source-mapping issue. It does not by itself prove the corpus lacks the relevant legal provision.

## Additional review flags

- **Low question-overlap heuristic:** P06 (PMLA survey power anchor) and D16 (DPDP penalty amount anchor). Their phrase presence was found, but the simple lexical-overlap heuristic was below threshold. This is not a semantic failure finding.
- **Version-ambiguous review:** K05 current and superseded PEP strings; K10 superseded marketing-firm monitoring; K16 superseded small-account paragraph; K18 superseded CKYCR; K20 superseded periodic updation. These are short or low-overlap phrase matches and need source-edition review.

## KYC provenance limitation

All KYC source chunks use the generic `Rbi Kyc Master Direction` label. The audit therefore cannot reliably distinguish the 2016 and 2025 editions. It cannot establish that a match belongs to the intended edition or prove temporal retrieval. The 40 KYC comparator records must remain version-ambiguous until the corpus metadata preserves edition-specific source identifiers.

## Recommended next engineering checks

1. Inspect the extracted source text and PDF extraction output for the 17 not-found records before changing any anchor wording.
2. Preserve edition-specific metadata (document title, circular/direction date, edition/version and page/paragraph) during extraction and chunk construction.
3. Rebuild a separate evaluation corpus snapshot with those provenance fields; do not overwrite the deployed Chroma collection as part of this audit.
4. Add retrieval-level tests that query the actual retriever with as-of dates and verify returned source edition and citation metadata.
5. Perform human legal/semantic review separately before describing these anchors as validated.

## Explicit limitations and preservation

- `human_semantic_validation=NOT_PERFORMED`.
- Phrase matching and lexical overlap do not establish answer correctness, legal sufficiency, applicability, or citation entailment.
- This audit does not test live ChromaDB retrieval.
- No changes to IFCB-10K, frozen model/SHAP artifacts, Neo4j, ChromaDB, Groq, or frontend were made by this audit branch.
