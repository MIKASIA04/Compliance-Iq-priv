"""Read-only source-provenance audit for ComplianceIQ.

This utility does not rewrite chunks.json, PDFs, ChromaDB, Neo4j, or model files.
Run from Backend/: python tools/audit_source_provenance.py
Optional: --chunks data/chunks.json --pdf-dir data/regulations --out results/source_provenance
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Only exact, edition-specific labels are mapped. Generic labels fail closed.
EXACT_SOURCE_IDS = {
    "pmla 2002": "pmla_2002",
    "prevention of money laundering act 2002": "pmla_2002",
    "dpdp 2023": "dpdp_2023",
    "dpdp act 2023 (rules 2025)": "dpdp_2023_rules_2025",
    "rbi kyc master direction 2016": "rbi_kyc_2016",
    "rbi kyc master direction 2023": "rbi_kyc_2023_legacy",
    "commercial banks kyc directions 2025": "rbi_commercial_banks_kyc_2025",
    "reserve bank of india commercial banks know your customer directions 2025": "rbi_commercial_banks_kyc_2025",
}
AMBIGUOUS_SOURCE_LABELS = {
    "rbi kyc master direction",
    "rbi kyc master directions",
    "rbi kyc direction",
    "rbi kyc",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def classify_source(label: Any) -> tuple[str, str]:
    normalized = " ".join(str(label or "").strip().lower().split())
    if normalized in EXACT_SOURCE_IDS:
        return EXACT_SOURCE_IDS[normalized], "EXACT_LABEL_ONLY_HASH_NOT_BOUND"
    if normalized in AMBIGUOUS_SOURCE_LABELS or "kyc master direction" in normalized:
        return "", "AMBIGUOUS_EDITION_FAIL_CLOSED"
    return "", "UNMAPPED_SOURCE_LABEL"


def load_chunks(path: Path) -> list[dict]:
    if not path.exists():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError(f"{path} must contain a JSON array")
    return [item for item in payload if isinstance(item, dict)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunks", type=Path, default=Path("data/chunks.json"))
    parser.add_argument("--pdf-dir", type=Path, default=Path("data/regulations"))
    parser.add_argument("--out", type=Path, default=Path("results/source_provenance"))
    args = parser.parse_args()

    now = datetime.now(timezone.utc).isoformat()
    args.out.mkdir(parents=True, exist_ok=True)

    chunks = load_chunks(args.chunks)
    by_label: dict[str, list[dict]] = defaultdict(list)
    for index, chunk in enumerate(chunks):
        label = str(chunk.get("source", chunk.get("regulation_id", ""))).strip()
        by_label[label].append({"index": index, "chunk": chunk})

    label_rows = []
    for label, entries in sorted(by_label.items(), key=lambda pair: pair[0].lower()):
        document_id, status = classify_source(label)
        sections = sorted({str(e["chunk"].get("section", "")) for e in entries})
        label_rows.append({
            "source_label": label,
            "chunk_count": len(entries),
            "candidate_document_id": document_id,
            "classification": status,
            "sections_sample": sections[:20],
            "edition_verified": False,
            "source_sha256_bound": False,
        })

    pdf_rows = []
    if args.pdf_dir.exists():
        for pdf in sorted(args.pdf_dir.rglob("*.pdf")):
            row = {
                "filename": str(pdf.relative_to(args.pdf_dir)),
                "size_bytes": pdf.stat().st_size,
                "sha256": sha256_file(pdf),
                "document_id": "",
                "official_source_url": "",
                "publication_date": "",
                "edition_verified": False,
                "note": "Hash inventory only; manually bind to an official RBI/Gazette source record.",
            }
            try:
                from pypdf import PdfReader
                reader = PdfReader(str(pdf))
                meta = reader.metadata or {}
                row["pdf_title_metadata"] = str(meta.get("/Title", "") or "")
                row["page_count"] = len(reader.pages)
            except ImportError:
                row["pdf_title_metadata"] = "pypdf unavailable; metadata not read"
            except Exception as exc:
                row["pdf_title_metadata"] = f"metadata_read_error: {type(exc).__name__}"
            pdf_rows.append(row)

    summary = {
        "audit_type": "READ_ONLY_SOURCE_PROVENANCE_INVENTORY",
        "generated_at_utc": now,
        "chunks_path": str(args.chunks),
        "chunks_found": args.chunks.exists(),
        "chunk_count": len(chunks),
        "pdf_directory": str(args.pdf_dir),
        "pdf_count": len(pdf_rows),
        "source_label_count": len(label_rows),
        "source_label_status_counts": dict(Counter(row["classification"] for row in label_rows)),
        "limitations": [
            "A source label is not proof of document identity.",
            "Exact label matches are candidates only until bound to an official source file hash.",
            "Generic KYC labels are deliberately classified as edition-ambiguous.",
            "PDF hashes do not prove RBI/Gazette authenticity; official URL and document metadata require manual verification.",
            "No chunk, PDF, vector-store, graph, model, or dataset was modified.",
        ],
    }

    (args.out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (args.out / "source_labels.json").write_text(json.dumps(label_rows, indent=2), encoding="utf-8")
    (args.out / "pdf_hash_inventory.json").write_text(json.dumps(pdf_rows, indent=2), encoding="utf-8")

    with (args.out / "source_labels.csv").open("w", newline="", encoding="utf-8") as stream:
        fields = ["source_label", "chunk_count", "candidate_document_id", "classification",
                  "edition_verified", "source_sha256_bound"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in label_rows:
            writer.writerow({key: row[key] for key in fields})

    print(json.dumps(summary, indent=2))
    print(f"Reports written to {args.out}; source corpus was not modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
