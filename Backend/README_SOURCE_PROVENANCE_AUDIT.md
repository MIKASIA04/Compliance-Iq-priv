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


## Executed repository inventory — 11 December 2026

The read-only inventory was executed in GitHub Actions on commit `60232c56ded42d59ba07f137466de1b4731ea649` (API validation workflow run #175). It completed successfully and uploaded the machine-readable report:

- Workflow: https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48637490513
- Artifact: https://github.com/MIKASIA04/Compliance-Iq-priv/actions/runs/48637490513/artifacts/16450839611
- Artifact SHA-256: `f20755e27a48d649abf4923a69a4fab434005bed9db9fe40f4a6ba3f23859399`

Observed inventory:
- 140 chunks in `data/chunks.json`.
- 6 local PDF files in `data/regulations/`.
- 0 source-manifest records (the manifest file does not yet exist).
- 3 distinct chunk source labels: 2 exact-label candidates whose document hashes are not bound, and 1 ambiguous KYC label.
- The ambiguous label `Rbi Kyc Master Direction` appears on chunk indices 71–139 (69 chunks), so it cannot distinguish the historical 2016 KYC edition from the 2025 Commercial Banks Directions.
- All 140 chunks lack immutable document/source IDs and page/paragraph locators. Their `section` values are generated chunk labels such as `chunk_1`, not legal provision locators.
- The inventory found six PDFs, but the current run has no manifest to bind any PDF to an official title, URL, edition, scope and expected SHA-256.

Result: `NEEDS_SOURCE_REMEDIATION`. This is the intended fail-closed outcome. The successful workflow means the inventory executed and its report was uploaded; it does not mean the source corpus passed provenance validation. No source corpus or runtime store was modified.

Next offline remediation: establish a reviewed manifest for the six existing PDFs, independently verify each PDF against its official issuing-authority source, and build a page-aware extraction/locator mapping in a separate evaluation directory. Do not relabel or rewrite the live chunks as a substitute for provenance, and do not rebuild the live vector/graph stores under this workstream.


## Official RBI base-page date verified directly

Direct retrieval of https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141 shows the base Directions as updated on **29 December 2025**, with identifier RBI/DOR/2025-26/169 and issue date 28 November 2025. It does not show a 27 November 2026 consolidated-page header. The 18 September 2026 and 27 November 2026 amendments must remain separate overlay records unless an official consolidated artifact is obtained. This corrects earlier repository notes that described the base page as consolidated through 27 November 2026.

The page confirms Commercial Banks scope and paragraph 3 exclusions. It also exposes paragraph text directly, allowing source-location checks, but it is not a retained PDF artifact. No SHA-256 of the RBI-issued PDF is claimed by this page retrieval.


## Correction — current RBI KYC consolidation date

The current official RBI master-direction page identifies the Commercial Banks KYC Directions as **Updated as on November 27, 2026**. The RBI Previous Versions page identifies the September 18, 2026 snapshot. The 29 December 2025 date is the earlier base consolidation / separate CKYCR amendment date, not the current consolidated-page date. The current page incorporates the amendment lineage, while the source-provenance inventory still requires a locally retained PDF and verified SHA-256 before a reproducible offline snapshot can be certified. Earlier notes in this file suggesting the current page is only updated as of 29 December 2025 are superseded and incorrect.
