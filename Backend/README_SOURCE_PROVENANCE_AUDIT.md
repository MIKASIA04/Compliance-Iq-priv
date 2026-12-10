# Read-only source provenance audit

Run from `Backend/`:

```bash
python tools/audit_source_provenance.py
python -m unittest tests.test_source_provenance_audit -v
```

The audit is deliberately read-only with respect to the source corpus and runtime stores. It reads local PDFs, `data/chunks.json`, and an optional `data/regulations/source_manifest.json`; it computes SHA-256 hashes and writes only a JSON report under `results/`. It does not extract PDFs, rewrite chunks, connect to ChromaDB or Neo4j, or rebuild an index.

## Expected source manifest

Create one JSON object per exact official source artifact. The tool checks these fields:

```json
[
  {
    "document_id": "rbi_commercial_banks_kyc_2025",
    "official_title": "Exact title printed by RBI",
    "issuing_authority": "Reserve Bank of India",
    "instrument_type": "Master Direction",
    "publication_date": "2025-11-28",
    "entity_scope": ["commercial_banks"],
    "source_file": "exact-local-pdf-filename.pdf",
    "source_file_sha256": "64-character SHA-256 digest",
    "source_url": "official RBI URL"
  }
]
```

Add edition-specific amendment records separately, with their own document IDs, dates, source files and hashes. Do not overwrite a base instrument's identity with a consolidated-page update date. Store instrument commencement and provision-level commencement as distinct fields when phased commencement applies.

## Current known limitation

The checked-in extraction script currently chunks PDF text into approximately 500-word blocks and retains only a derived filename label, chunk number and generic status. It does not preserve page numbers, paragraph locators, immutable document IDs, source hashes, entity scope or provision commencement. The audit explicitly fails any chunk that lacks an immutable document/source ID or a page/paragraph locator. Its demo fallback can also create synthetic placeholder chunks when no PDFs are found. The vector-store builder deletes and recreates the collection, so **do not run it as part of this audit**.

The current KYC label `Rbi Kyc Master Direction` is ambiguous between historical and newer editions. The report fails closed rather than guessing. A correct repair requires authentic official PDFs, a reviewed manifest, page-aware extraction and a separate snapshot evaluation. This utility does not perform those changes.

## Report interpretation

`PASS` means only that the local files and supplied manifest pass these structural checks. It is not a legal validation or a guarantee that the PDFs are complete/current. `NEEDS_SOURCE_REMEDIATION` is expected until authentic source PDFs and a complete manifest are present and chunk provenance is edition-specific.
