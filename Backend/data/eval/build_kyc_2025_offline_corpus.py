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
REQUIRED_UPDATE = "updated as on november 27, 2026"
# Guard against accidentally ingesting only the base 2025 text while labelling it
# as the 27-Nov-2026 consolidation. These markers are from the 27-Nov-2026
# Second Amendment as reproduced in RBI's current consolidated page.
REQUIRED_SECOND_AMENDMENT_MARKERS = (
    "debit hold",
    "highly suspicious account",
    "highly suspicious transaction",
    "money mule account",
)
REQUIRED_SOP_DATE = re.compile(r"(?:july\\s+1,?\\s+2027|1st\\s+july,?\\s+2027|1\\s+july\\s+2027)", re.IGNORECASE)


def split_paragraphs(text: str) -> list[str]:
    """Split extracted text on blank lines while preserving paragraph text."""
    return [p.strip() for p in re.split(r"\n\s*\n+", text) if p.strip()]


def validate_source(text: str) -> None:
    normalized = re.sub(r"\s+", " ", text).casefold()
    checks = {
        "Commercial Banks scope/title": REQUIRED_TITLE in normalized,
        "2025 Directions title": REQUIRED_INSTRUMENT in normalized,
        "27 November 2026 current consolidated page": REQUIRED_UPDATE in normalized,
    }
    missing = [name for name, passed in checks.items() if not passed]
    missing_amendments = [
        marker for marker in REQUIRED_SECOND_AMENDMENT_MARKERS
        if marker not in normalized
    ]
    if not REQUIRED_SOP_DATE.search(normalized):
        missing_amendments.append("SOP commencement date (1 July 2027 or equivalent)")
    if missing_amendments:
        missing.append(
            "27 November 2026 Second Amendment text markers: "
            + ", ".join(missing_amendments)
        )
    if missing:
        raise ValueError(
            "Input does not identify the required consolidated RBI source; "
            "missing: " + "; ".join(missing)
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
            "source_version": "current_consolidated_updated_2026-11-27_with_amendment_lineage_recorded",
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
        "source_version": "current_consolidated_updated_2026-11-27",
        "amendment_lineage": [
            {
                "date": "2025-12-29",
                "reference": "RBI/2025-26/166",
                "topic": "CKYCR paragraph 65 explanation",
                "official_source": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13242&Mode=0",
            },
            {
                "date": "2026-09-18",
                "reference": "RBI/2026-27/257",
                "topic": "Certified Copy provision extended to specified FPI cases",
                "official_source": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13699&Mode=0",
            },
            {
                "date": "2026-11-27",
                "reference": "RBI/2026-27/311",
                "topic": "Definitions and suspected money-mule/highly-suspicious transaction debit-hold SOP",
                "commencement": "2027-07-01_or_earlier_bank_elected_date",
                "official_source": "https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13763",
            },
        ],
        "second_amendment_text_markers_verified": list(REQUIRED_SECOND_AMENDMENT_MARKERS),
        "record_count": len(records),
        "records": records,
        "limitations": [
            "The source text must be extracted from the exact RBI consolidated page and retained with its own hash.",
            "Presence of amendment markers is a source-version gate, not byte-level authenticity or legal review.",
            "The 27-Nov-2026 SOP commencement is 1-Jul-2027 or an earlier date selected by a bank; publication does not make it universally operative immediately.",
            "This corpus is isolated evaluation material and does not update live chunks, ChromaDB, or Neo4j.",
        ],
    }
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} isolated paragraph records to {output}")
    print("Live chunks.json, Neo4j, and ChromaDB were not accessed or modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
