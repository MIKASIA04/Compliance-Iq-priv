# Entity-scoped regulatory metadata specification

Status: design specification only — not implemented in the runtime registry or graph.
Prepared: 8 December 2026.

## Purpose

Prevent a document that applies to one class of regulated entity from being treated as the universal successor for every entity. Preserve the difference between publication/update dates and provision commencement dates. This document does not create or modify Neo4j nodes, ChromaDB collections, source PDFs, or runtime retrieval behavior.

## Required document fields

Each instrument record should carry:

| Field | Type | Requirement |
|---|---|---|
| document_id | stable string | Unique across editions and entity scopes |
| official_title | string | Exact title from issuing authority |
| issuing_authority | string | RBI or other issuing authority |
| instrument_type | enum/string | Master direction, direction, act, rule, circular, amendment |
| reference_number | string/null | Exact RBI notification/direction number when published |
| entity_scope | array of enums | Explicit covered entity classes; never infer from a generic label |
| excluded_entities | array of enums | Explicit exclusions stated by the source |
| publication_date | date | Date issued/published |
| effective_from | date/null | Instrument-level commencement only when stated |
| provision_effectivity | array | Provision/paragraph, commencement date, trigger and source evidence for phased dates |
| updated_as_of | date/null | Consolidated text update date; not a substitute for commencement |
| repealed_on | date/null | Repeal date when explicitly established |
| repeal_scope | array/null | Entities/provisions to which repeal applies |
| amendments | array | Amendment document IDs and provisions changed |
| source_url | URL | Official source landing page |
| source_file_sha256 | hex/null | Hash of downloaded source file |
| retrieved_at | timestamp | Retrieval timestamp |
| page_paragraph_provenance | array | Page, paragraph, section and extracted text reference |

## Relationship model

Represent succession as a scoped, dated relation rather than an unqualified edge:

- successor_document_id
- predecessor_document_id
- relationship_type (e.g. SUPERSEDES, AMENDS, REPEALS)
- entity_scope
- effective_from
- affected_provisions (optional)
- source_document_id and page/paragraph provenance
- verification_status and reviewer/date

A successor relation must never be applied outside its declared entity scope. If entity type, effective date, or provision scope is missing or ambiguous, the resolver must return unknown/needs-review rather than guess.

## Initial instrument inventory from the source audit

This inventory is a change-planning aid, not a complete legal applicability opinion. Confirm the latest official RBI text and all amendments before implementing.

| Instrument family | Document edition | Entity scope to encode | Date handling / caution |
|---|---|---|---|
| Fraud risk management | RBI Fraud Risk Management Directions 2024 | Commercial banks (including RRBs) and AIFIs, as described in the 2024 instrument | Do not assume a later commercial-bank instrument globally replaces this multi-entity edition |
| Fraud risk management | Commercial Banks Fraud Risk Management Directions 2026 | Commercial banks as defined in the 2026 instrument; SFBs, Payments Banks and LABs excluded | Source audit records issue/effective date 31 Jul 2026; successor edge must be commercial-bank scoped |
| Fraud risk management | RRB Fraud Risk Management Directions 2026 | RRBs | Separate 2026 instrument; encode independently |
| Fraud risk management | AIFI Fraud Risk Management Directions 2026 | EXIM Bank, NABARD, NHB, SIDBI and NaBFID | Separate 2026 instrument; encode independently |
| KYC | Commercial Banks KYC Directions 2025 | Commercial banks | Consolidated text update date must be distinct from provision commencement |
| KYC | SFB KYC Directions 2025 | Small Finance Banks | Separate entity-specific edition |
| KYC | Payments Banks KYC Directions 2025 | Payments Banks | Separate entity-specific edition |
| KYC | LAB KYC Directions 2025 | Local Area Banks | Separate entity-specific edition |
| KYC | RRB KYC Directions 2025 | Regional Rural Banks | Source audit notes a second amendment with commencement from 1 Jul 2027 or an earlier date chosen by a bank; model provision-level commencement |

Official source links captured in the accompanying Reviewer 1e/1h audit:

- 2024 Fraud Risk Management Directions: https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=12702
- Commercial Banks Fraud Risk Management Directions 2026: https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13641
- RRB Fraud Risk Management Directions 2026: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13599
- AIFI Fraud Risk Management Directions 2026: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13596
- Commercial Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141
- SFB KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13109
- Payments Banks KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090
- LAB KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13064
- RRB KYC Directions 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13040
- RRB KYC second amendment: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13766

## Resolver acceptance criteria

1. Same query + as-of date + institution type must resolve to the same edition deterministically.
2. A commercial-bank-only successor must not supersede an instrument for an SFB, Payments Bank, LAB, RRB or AIFI unless a separate source establishes that relation.
3. A query without institution type must not silently choose an entity-restricted edition where the result could differ by entity.
4. Publication date, consolidated update date, instrument commencement and provision-level commencement must remain separate.
5. A source with phased commencement must resolve to unknown for provisions whose effective date cannot be established.
6. Every succession/repeal result must be traceable to an official source and page/paragraph.
7. Unknown entity labels, missing metadata and conflicting source versions must fail closed and surface a review reason.
8. Unit tests must cover each entity class, dates immediately before/on/after commencement, excluded entity classes, and missing institution metadata.

## Implementation boundary

This specification deliberately does not update `Backend/ml/regulation_registry.py`, extraction, vector-store metadata, or graph construction. Before implementation, obtain a fresh source snapshot, verify hashes and amendments, agree the canonical entity taxonomy, then implement and test the registry separately. Neo4j remains untouched unless explicitly authorised.
