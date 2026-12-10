# Source provenance audit (read-only)

Run from `Backend/`:

```bash
python tools/audit_source_provenance.py
```

Optional paths:

```bash
python tools/audit_source_provenance.py --chunks data/chunks.json --pdf-dir data/regulations --out results/source_provenance
```

Outputs:
- `summary.json`: counts and limitations.
- `source_labels.json/.csv`: observed chunk labels and fail-closed classification.
- `pdf_hash_inventory.json`: SHA-256 inventory for local PDFs, with optional PDF title/page metadata when `pypdf` is installed.

**Safety:** this is an inventory-only tool. It does not change `chunks.json`, rename files, infer an official source from a filename, alter extraction, rebuild ChromaDB, connect to Neo4j, or touch model/dataset artifacts. Generic KYC labels are explicitly edition-ambiguous. Even exact source-label matches are only candidates until a human binds them to an official source URL and a verified file hash.
