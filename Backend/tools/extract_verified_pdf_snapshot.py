"""Build a page-aware, isolated evaluation snapshot from one verified source PDF.

Run from Backend/. This utility never reads/writes data/chunks.json and never
connects to ChromaDB or Neo4j. Output is restricted to data/eval/.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = (
    "document_id", "official_title", "issuing_authority", "instrument_type",
    "publication_date", "entity_scope", "source_file", "source_file_sha256",
    "source_url",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def validate_manifest_record(record: dict[str, Any], pdf_path: Path) -> str:
    if not isinstance(record, dict):
        raise ValueError("manifest record must be an object")
    missing = [field for field in REQUIRED_FIELDS if record.get(field) in (None, "", [])]
    if missing:
        raise ValueError("manifest record missing required fields: " + ", ".join(missing))
    if not str(record["source_url"]).startswith("https://"):
        raise ValueError("source_url must use HTTPS")
    if not isinstance(record["entity_scope"], list) or not all(
        isinstance(item, str) and item.strip() for item in record["entity_scope"]
    ):
        raise ValueError("entity_scope must be a non-empty array of strings")
    try:
        date.fromisoformat(str(record["publication_date"]))
    except ValueError as exc:
        raise ValueError("publication_date must be ISO YYYY-MM-DD") from exc
    expected = str(record["source_file_sha256"]).lower()
    if len(expected) != 64 or any(ch not in "0123456789abcdef" for ch in expected):
        raise ValueError("source_file_sha256 must be a 64-character hexadecimal digest")
    if not pdf_path.is_file():
        raise FileNotFoundError(f"source PDF does not exist: {pdf_path}")
    actual = sha256_file(pdf_path)
    if actual != expected:
        raise ValueError("source PDF SHA-256 does not match the manifest")
    if Path(str(record["source_file"])).name != pdf_path.name:
        raise ValueError("manifest source_file basename does not match supplied PDF")
    return actual


def _paragraphs(page_text: str) -> list[str]:
    # Preserve only paragraph boundaries present in extracted text. If the PDF
    # extraction has no blank-line boundaries, retain the page as one unit.
    return [part.strip() for part in __import__("re").split(r"\\n[ \\t]*\\n+", page_text) if part.strip()]


def build_page_records(pages: list[str], record: dict[str, Any], pdf_sha256: str) -> list[dict]:
    output = []
    for page_number, page_text in enumerate(pages, start=1):
        if not page_text or not page_text.strip():
            continue
        paragraphs = _paragraphs(page_text)
        for paragraph_index, paragraph in enumerate(paragraphs, start=1):
            output.append({
                "chunk_id": f"{record['document_id']}_p{page_number:04d}_para{paragraph_index:03d}",
                "document_id": record["document_id"],
                "source_title": record["official_title"],
                "issuing_authority": record["issuing_authority"],
                "instrument_type": record["instrument_type"],
                "publication_date": record["publication_date"],
                "entity_scope": record["entity_scope"],
                "source_url": record["source_url"],
                "source_file": record["source_file"],
                "source_file_sha256": pdf_sha256,
                "page_number": page_number,
                "paragraph_index": paragraph_index,
                "paragraph_locator_status": (
                    "extracted_blank_line_boundary"
                    if len(paragraphs) > 1 else "page_only_no_reliable_paragraph_boundary"
                ),
                "text": paragraph,
                "text_sha256": hashlib.sha256(paragraph.encode("utf-8")).hexdigest(),
                "validation_status": "isolated_source_snapshot_not_legal_adjudication",
            })
    if not output:
        raise ValueError("PDF extraction produced no non-empty page text")
    return output


def extract_pdf(pdf_path: Path, record: dict[str, Any]) -> dict:
    source_hash = validate_manifest_record(record, pdf_path)
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("pypdf is required; install Backend requirements") from exc
    reader = PdfReader(str(pdf_path), strict=True)
    if reader.is_encrypted:
        raise ValueError("encrypted PDFs are not accepted by this offline extractor")
    pages = [(page.extract_text() or "") for page in reader.pages]
    records = build_page_records(pages, record, source_hash)
    return {
        "snapshot_type": "isolated_offline_evaluation_only",
        "live_chunks_modified": False,
        "neo4j_accessed": False,
        "chromadb_accessed": False,
        "source_document": {key: record[key] for key in REQUIRED_FIELDS},
        "source_pdf_sha256": source_hash,
        "page_count": len(pages),
        "record_count": len(records),
        "records": records,
        "limitations": [
            "The supplied SHA-256 binds this local file to the manifest but does not independently prove issuing-authority authenticity.",
            "PDF text extraction may not preserve visual reading order, tables, footnotes, or paragraph boundaries.",
            "Page numbers are PDF page indices, not necessarily printed page labels.",
            "No legal applicability or semantic correctness is adjudicated.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path,
                        help="JSON array containing exactly one matching source record")
    parser.add_argument("--output", required=True, type=Path,
                        help="Output JSON path, restricted to Backend/data/eval/")
    args = parser.parse_args()

    output_root = Path("data/eval").resolve()
    output_path = args.output.resolve()
    try:
        output_path.relative_to(output_root)
    except ValueError as exc:
        raise ValueError("output must be inside Backend/data/eval/") from exc

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    if not isinstance(manifest, list) or len(manifest) != 1:
        raise ValueError("manifest file must contain exactly one source record")
    payload = extract_pdf(args.pdf, manifest[0])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\\n",
                            encoding="utf-8")
    print(f"Wrote {payload['record_count']} page-aware records to {output_path}")
    print("Live chunks.json, Neo4j, and ChromaDB were not accessed or modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
