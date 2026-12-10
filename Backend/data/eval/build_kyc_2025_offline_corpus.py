"""Build an isolated, offline paragraph corpus from the official RBI consolidated
Commercial Banks KYC Directions text.

This utility never writes Backend/data/chunks.json and never imports or calls the
Neo4j, ChromaDB, chatbot, or retrieval clients. Input must be plain text extracted
from the official consolidated RBI document after source/version verification.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

SOURCE_URL = "https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13141"
REQUIRED_TITLE = "commercial banks"
REQUIRED_INSTRUMENT = "directions, 2025"
REQUIRED_UPDATE = "updated as on december 29, 2025"


def split_paragraphs(text: str) -> list[str]:
    """Split extracted text on blank lines while preserving paragraph text."""
    return [p.strip() for p in re.split(r"\n\s*\n+", text) if p.strip()]


def validate_source(text: str) -> None:
    normalized = re.sub(r"\s+", " ", text).casefold()
    checks = {
        "Commercial Banks scope/title": REQUIRED_TITLE in normalized,
        "2025 Directions title": REQUIRED_INSTRUMENT in normalized,
        "29 December 2025 base consolidated page": REQUIRED_UPDATE in normalized,
    }
    missing = [name for name, passed in checks.items() if not passed]
    if missing:
        raise ValueError(
            "Input does not identify the required consolidated RBI source; "
            "missing: " + ", ".join(missing)
        )


def build_records(text: str) -> list[dict]:
    validate_source(text)
    paragraphs = split_paragraphs(text)
    records = []
    for index, paragraph in enumerate(paragraphs, start=1):
        # Keep paragraph labels when present; do not infer or fabricate labels.
        match = re.search(
            r"(?i)(?:paragraph\s+)?(\d{1,3}(?:\(\d+\))?(?:\([a-z]\))?)\s*[.):-]",
            paragraph[:160],
        )
        label = match.group(1) if match else None
        digest = hashlib.sha256(paragraph.encode("utf-8")).hexdigest()
        records.append({
            "chunk_id": f"rbi_kyc_cb_2025_20261127_{index:04d}",
            "source_id": "rbi_kyc_commercial_banks_2025",
            "source_title": "Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025",
            "source_version": "base_consolidated_updated_2025-12-29_with_separate_amendment_overlays_through_2026-11-27",
            "source_url": SOURCE_URL,
            "source_scope": "Commercial Banks only; paragraph 3 exclusions apply",
            "paragraph_label": label,
            "paragraph_index": index,
            "text": paragraph,
            "text_sha256": digest,
            "validation_status": "source_text_ingested_offline_not_legal_adjudication",
        })
    if not records:
        raise ValueError("No paragraphs were extracted from the source text.")
    return records


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-text", required=True, help="UTF-8 plain-text extraction of the official RBI consolidated page/document.")
    parser.add_argument("--output", default="data/eval/kyc_2025_commercial_banks_offline/chunks.json")
    parser.add_argument("--source-pdf", help="Optional exact official source PDF; hash is recorded but authenticity is not independently adjudicated.")
    args = parser.parse_args()
    source_path = Path(args.source_text)
    text = source_path.read_text(encoding="utf-8")
    records = build_records(text)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    source_pdf = Path(args.source_pdf) if args.source_pdf else None
    if source_pdf is not None and not source_pdf.is_file():
        raise FileNotFoundError(f"Source PDF does not exist: {source_pdf}")
    payload = {
        "corpus_type": "isolated_offline_evaluation_only",
        "live_corpus_modified": False,
        "source_file": source_path.name,
        "source_file_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
        "source_pdf_file": source_pdf.name if source_pdf else None,
        "source_pdf_sha256": hashlib.sha256(source_pdf.read_bytes()).hexdigest() if source_pdf else None,
        "source_pdf_hash_status": (
            "local_hash_recorded_official_authenticity_not_independently_verified"
            if source_pdf else "source_pdf_not_supplied"
        ),
        "source_url": SOURCE_URL,
        "source_version": "base_consolidated_updated_2025-12-29_with_separate_amendment_overlays_through_2026-11-27",
        "amendments_to_overlay": [
            {"date": "2025-12-29", "reference": "RBI/2025-26/166", "topic": "CKYCR paragraph 65 explanation"},
            {"date": "2026-09-18", "reference": "RBI/2026-27/257", "topic": "certified-copy provision and FPIs"},
            {"date": "2026-11-27", "reference": "RBI/2026-27/311", "topic": "money-mule/debit-hold SOP; effective 2027-07-01 or earlier bank-selected date"},
        ],
        "record_count": len(records),
        "records": records,
    }
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} isolated paragraph records to {output}")
    print("Live chunks.json, Neo4j, and ChromaDB were not accessed or modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
