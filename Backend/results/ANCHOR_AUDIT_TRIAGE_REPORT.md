# ComplianceIQ anchor-audit triage report

**Latest run:** GitHub Actions run 48024127819  
**Audited commit:** 3062dd6fd4bea711808a263273e8859d643e7d6e  
**Scope:** 51 primary questions (20 KYC, 15 PMLA, 16 DPDP) and 20 historical KYC comparator strings, producing 71 anchor records.

## Latest automated outcome

| Automated status | Records |
|---|---:|
| Exact-match heuristic pass | 28 |
| Version-ambiguous KYC match | 21 |
| Anchor not found | 13 |
| Version-ambiguous KYC review | 6 |
| Low question-overlap review | 3 |
| **Total** | **71** |

There are 58 normalized exact-phrase matches (28 heuristic passes, 21 version-ambiguous matches, 6 version-ambiguous reviews and 3 low-overlap matches). This is a phrase-presence count, not an accuracy score.

Compared with the first run (25 exact-match heuristic passes and 17 not-found records), the updated normalization removed four not-found results and shifted three phrase-present records into the low-overlap review category. The change is an OCR/PDF footnote-marker normalization adjustment; it is not a human correction of legal anchors.

## Records not found in the mapped source chunks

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

**Interpretation:** not found means only that this exact normalized phrase was not found in chunks assigned to the mapped source label. It may reflect wording differences, chunking/extraction differences, a wrong or incomplete anchor, or source mapping. It does not prove the relevant legal provision is absent from the source PDF.

## Additional review flags

- **Low question-overlap heuristic:** P01 (PMLA money-laundering definition), P06 (PMLA survey power) and D16 (DPDP penalty amount). Their phrase presence was found, but the simple lexical-overlap heuristic was below threshold. This is not a semantic failure finding.
- **Version-ambiguous review:** K05 current and superseded PEP strings; K10 superseded marketing-firm monitoring; K16 superseded small-account paragraph; K18 superseded CKYCR; K20 superseded periodic updation. These are short or low-overlap phrase matches and need source-edition review.

## KYC provenance limitation

All KYC source chunks use the generic `Rbi Kyc Master Direction` label. The audit cannot reliably distinguish the 2016 and 2025 editions. It cannot establish that a match belongs to the intended edition or prove temporal retrieval. All 40 KYC comparator records remain version-ambiguous until corpus metadata preserves edition-specific source identifiers.

## Recommended next engineering checks

1. Inspect extracted source text and PDF extraction output for the 13 not-found records before changing anchor wording.
2. Preserve edition-specific metadata (document title, circular/direction date, edition/version and page/paragraph) during extraction and chunk construction.
3. Build a separate evaluation corpus snapshot with provenance fields; do not overwrite the deployed Chroma collection as part of this audit.
4. Add retrieval-level tests that query the actual retriever with as-of dates and verify returned source edition and citation metadata.
5. Perform human legal/semantic review separately before describing these anchors as validated.

## Explicit limitations and preservation

- `human_semantic_validation=NOT_PERFORMED`.
- Phrase matching and lexical overlap do not establish answer correctness, legal sufficiency, applicability, or citation entailment.
- This audit does not test live ChromaDB retrieval.
- No changes to IFCB-10K, frozen model/SHAP artifacts, Neo4j, ChromaDB, Groq, or frontend were made by this audit branch.
