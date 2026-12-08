# Reviewer 1e and 1h technical audit
Audit date: 2026-12-08
Base: complianceiq/integration-hardening
Scope: offline source/code audit only. No Neo4j, ChromaDB, Groq, IFCB-10K, model, or SHAP artifact was accessed or modified.

## R1h — Regulatory metadata and source synchronisation

### Official-source findings

| Family / instrument | Official RBI source | Publication / update | Applicability / effective point | Metadata consequence |
|---|---|---|---|---|
| Fraud risk management 2024 | https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=12702 | 15 Jul 2024 | Applies to commercial banks (including RRBs) and AIFIs; superseded the 2016 fraud-classification directions | This is a multi-entity instrument, not a universal predecessor that can be globally replaced by the commercial-bank-only 2026 instrument. |
| Commercial Banks Fraud Risk Management Directions 2026 | https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13641 | 31 Jul 2026 | Effective immediately; “Commercial Banks” expressly excludes SFBs, Payments Banks and LABs | Successor relationship to the 2024 instrument must be scoped to commercial banks. |
| Regional Rural Banks Fraud Risk Management Directions 2026 | https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13599 | 31 Jul 2026 | Effective immediately; applies to RRBs | Separate RRB instrument; do not infer it from the commercial-bank direction. |
| All India Financial Institutions Fraud Risk Management Directions 2026 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13596 | 31 Jul 2026 | Effective immediately; applies to EXIM Bank, NABARD, NHB, SIDBI and NaBFID | Separate AIFI instrument; do not infer it from the commercial-bank direction. |
| Commercial Banks KYC Directions 2025 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141 | 28 Nov 2025; updated 27 Nov 2026 | Commercial banks | Edition-specific source. |
| Small Finance Banks KYC Directions 2025 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13109 | 28 Nov 2025; updated 27 Nov 2026 | SFBs | Separate edition; must not be resolved to the commercial-bank KYC document. |
| Payments Banks KYC Directions 2025 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090 | 28 Nov 2025; updated 27 Nov 2026 | Payments Banks | Separate edition. |
| Local Area Banks KYC Directions 2025 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13064 | 28 Nov 2025; updated 27 Nov 2026 | LABs | Separate edition. |
| Regional Rural Banks KYC Directions 2025 | https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13040 | 28 Nov 2025; updated 27 Nov 2026 | RRBs | Separate edition. The 27 Nov 2026 second amendment specifies commencement from 1 Jul 2027 or an earlier date chosen by a bank; do not treat every amended provision as effective on 27 Nov 2026. See https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13766 |

### Confirmed registry risks in the reviewed integration branch

1. The registry currently has only `rbi_kyc_2016` and `rbi_kyc_2025`, with the latter labelled commercial-bank scope. It does not represent the separate 2025 KYC directions for SFBs, Payments Banks, LABs and RRBs. A generic 2016 KYC node plus a commercial-bank successor is not a complete current KYC map for all those entity classes.
2. The registry has `rbi_fraud_2024` and `rbi_fraud_2026`, with a `SUPERSEDES` relation from 2026 to 2024. The temporal resolver's scope guard helps avoid applying the commercial-bank successor to some out-of-scope entities, but the registry omits the separately issued 2026 RRB and AIFI instruments. The paper's ten-node/eight-edge graph description therefore does not represent the full 2026 fraud-instrument split.
3. The 2024 fraud instrument covered commercial banks (including RRBs) and AIFIs. The 2026 commercial-bank direction expressly excludes SFBs, Payments Banks and LABs. The exact current fraud-direction status for those excluded categories must be established from their own applicable RBI instruments before asserting that the 2024 direction is or is not still current for them.
4. The 2025 Commercial Banks KYC page is updated as of 27 Nov 2026. The same update date appears on the SFB, Payments Banks, LAB and RRB KYC pages, but the amendments are separate entity-specific documents. The RRB second amendment expressly states commencement from 1 Jul 2027 or earlier implementation by a bank; update date and provision-effective date must be separate fields.
5. The corpus audit in PR #4 shows that KYC chunks are labelled generically as `Rbi Kyc Master Direction`; the phrase audit cannot distinguish the 2016 source PDF from the 2025 Commercial Banks PDF. This is a provenance failure, not a legal-anchor validation result.

### Required metadata model

For every regulatory document, preserve at least:
- stable document ID and exact official title;
- issuing authority and RBI notification / direction reference number;
- entity scope as an explicit set (not a broad free-text label);
- issue/publication date;
- commencement/effective date, including provision-level or phased dates where applicable;
- consolidated-text “updated as on” date;
- amendment documents and the provisions they change;
- repeal date and repeal scope;
- source URL, downloaded-file hash, retrieval timestamp and page/paragraph provenance.

Represent supersession as a scoped relation, e.g. successor document + predecessor document + entity scope + effective date. Do not treat “updated as on” as the effective date of every amendment. Keep “snapshot” wording in the manuscript unless source synchronisation is automated and verified.

### Manuscript-safe correction

The current description that the 2026 Commercial Banks Fraud Risk Management Directions supersede the 2024 Directions must be qualified: the 2026 instrument applies to commercial banks as defined in that instrument, while RBI separately issued 2026 fraud directions for RRBs and AIFIs. The 2024 instrument had covered commercial banks (including RRBs) and AIFIs. The system's current graph is a limited configured snapshot and should not be described as a complete entity-specific legal applicability model.

No registry or graph mutation is made by this audit. The findings are a source-backed change specification for a separate reviewed implementation.

## R1e — Retrieval evaluation code audit

### Findings

1. The legacy `Backend/ml/evaluate_citations.py` contains 18 questions, not the 57-question passage-level evaluation requested by Reviewer 1.
2. Its KYC questions expect `rbi_kyc_2023`, while the current registry has `rbi_kyc_2016` and `rbi_kyc_2025`. Those expected IDs are stale and will not provide a valid edition-level gold label.
3. The script evaluates one selected citation per answer using citation presence, current-version status and regulation-ID match. It does not evaluate passage-level relevance, ranking, retrieval recall, source-edition correctness or answer faithfulness.
4. The flat baseline sets “current-version identified” to zero by definition. Comparing that field directly with GraphRAG is not a neutral retrieval comparison; it measures a capability that flat mode is defined not to perform.
5. The script prints aggregate percentages but does not persist a complete per-question/per-passage machine-readable result, making independent review and error analysis difficult.
6. PR #4's 71-record phrase audit is not a substitute: it is a static phrase-presence heuristic over the checked-in chunk snapshot, not live retrieval. It reports 28 heuristic passes, 21 version-ambiguous matches, 13 not-found records, 6 version-ambiguous reviews and 3 low-overlap reviews; human semantic/legal validation was not performed.
7. The anchor-audit report confirms that all 40 KYC comparator records are version-ambiguous because both KYC editions share the generic source label. The indexed corpus must carry edition-specific provenance before a temporal retrieval score is meaningful.
8. The chatbot implementation comments explicitly distinguish the local registry-temporal path from live Neo4j GraphRAG. The paper must name the evaluated path accurately and must not describe a mocked/offline test as live graph evaluation.

### Required evaluation protocol before results can be reported

- Freeze a separate evaluation corpus snapshot with edition-specific source IDs, document titles, issue/effective/update dates, entity scope, page and paragraph metadata. Do not overwrite a deployed Chroma collection as part of the audit.
- Define 57 questions with expected regulation family, expected document edition, expected passage/section, as-of date and institution type. Keep the gold evidence separate from the indexed corpus.
- Evaluate retrieved passages at fixed k (at minimum Recall@k, Precision@k and MRR/nDCG where ranking is meaningful); separately score edition correctness and entity/date applicability.
- Run flat and temporal/graph modes on the same question set, corpus snapshot, embedding model and top-k. Record mode-specific errors rather than forcing a “current” score to zero for one mode.
- Save raw retrieved chunk IDs, source metadata, ranks, scores, generated answers and citations per question; calculate aggregate and per-family results from those records.
- Conduct a documented semantic review of a sample of retrieved evidence and answer faithfulness. Keep any human ratings separate from automatic lexical metrics.

### Execution status

Not run: live Chroma retrieval, live Neo4j graph resolution, Groq generation, passage-level 57-question evaluation, and human answer-faithfulness review. No credentials or live services were used. This audit deliberately does not configure, access or modify Neo4j/ChromaDB/Groq.

## Status

- R1h: official source audit completed for the instruments listed above; implementation of the missing entity-specific metadata remains a separate code change and graph update is intentionally excluded.
- R1e: legacy evaluation code audited; evaluation protocol and blockers documented; no live retrieval result is claimed.
