"""Read-only source-provenance audit for ComplianceIQ.

Run from Backend/: python tools/audit_source_provenance.py
Optional: --chunks data/chunks.json --pdf-dir data/regulations --out results/source_provenance

The audit inventories evidence and fails closed. It never edits source files or
connects to ChromaDB/Neo4j.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

EXACT_SOURCE_IDS = {
    "pmla 2002": "pmla_2002",
    "prevention of money laundering act 2002": "pmla_2002",
    "dpdp 2023": "dpdp_2023",
    "dpdp act 2023 (rules 2025)": "dpdp_2023_rules_2025",
    "rbi kyc master direction 2016": "rbi_kyc_2016",
    "rbi kyc master direction 2023": "rbi_kyc_2023_legacy",
    "commercial banks kyc directions 2025": "rbi_commercial_banks_kyc_2025",
    "commercial banks kyc 2025": "rbi_commercial_banks_kyc_2025",
    "reserve bank of india commercial banks know your customer directions 2025": "rbi_commercial_banks_kyc_2025",
}
AMBIGUOUS_SOURCE_LABELS = {
    "rbi kyc master direction", "rbi kyc master directions",
    "rbi kyc direction", "rbi kyc",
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


def _read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def audit(pdf_dir: Path, chunks_path: Path, manifest_path: Path) -> dict:
    """Return a deterministic, read-only audit summary for tests and callers."""
    chunks = _read_json(chunks_path, [])
    manifest = _read_json(manifest_path, [])
    if not isinstance(chunks, list) or not isinstance(manifest, list):
        raise ValueError("chunks and source manifest must both be JSON arrays")

    pdf_hashes = {}
    if pdf_dir.exists():
        for pdf in pdf_dir.rglob("*.pdf"):
            pdf_hashes[pdf.name] = sha256_file(pdf)

    manifest_by_id = {}
    manifest_issues = []
    for index, row in enumerate(manifest):
        if not isinstance(row, dict):
            manifest_issues.append(f"manifest row {index}: not an object")
            continue
        document_id = str(row.get("document_id", "")).strip()
        if not document_id:
            manifest_issues.append(f"manifest row {index}: missing document_id")
            continue
        if document_id in manifest_by_id:
            manifest_issues.append(f"manifest row {index}: duplicate document_id {document_id}")
        manifest_by_id[document_id] = row
        for field in ("official_title", "issuing_authority", "instrument_type",
                      "publication_date", "entity_scope", "source_file",
                      "source_file_sha256", "source_url"):
            if row.get(field) in (None, "", []):
                manifest_issues.append(f"{document_id}: missing {field}")
        digest = str(row.get("source_file_sha256", "")).lower()
        if digest and (len(digest) != 64 or any(ch not in "0123456789abcdef" for ch in digest)):
            manifest_issues.append(f"{document_id}: invalid source_file_sha256")
        if row.get("source_url") and not str(row["source_url"]).startswith("https://"):
            manifest_issues.append(f"{document_id}: source_url must use HTTPS")
        if row.get("publication_date"):
            try:
                datetime.fromisoformat(str(row["publication_date"]))
            except ValueError:
                manifest_issues.append(f"{document_id}: invalid publication_date")
        if row.get("entity_scope") and not isinstance(row["entity_scope"], list):
            manifest_issues.append(f"{document_id}: entity_scope must be an array")

    file_hash_mismatches = []
    for row in manifest:
        if not isinstance(row, dict):
            continue
        filename = str(row.get("source_file", ""))
        expected = str(row.get("source_file_sha256", "")).lower()
        actual = pdf_hashes.get(Path(filename).name)
        if filename and expected and actual and expected != actual:
            file_hash_mismatches.append({
                "source_file": filename, "expected_sha256": expected,
                "actual_sha256": actual, "document_id": row.get("document_id", ""),
            })
        elif filename and expected and not actual:
            file_hash_mismatches.append({
                "source_file": filename, "expected_sha256": expected,
                "actual_sha256": None, "document_id": row.get("document_id", ""),
                "issue": "manifest source file not found",
            })

    ambiguous_kyc_labels = []
    chunk_metadata_issues = []
    unmapped_labels = []
    for index, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            chunk_metadata_issues.append(f"chunk {index}: not an object")
            continue
        label = chunk.get("source", chunk.get("regulation_id", ""))
        _, classification = classify_source(label)
        if classification == "AMBIGUOUS_EDITION_FAIL_CLOSED":
            ambiguous_kyc_labels.append({"index": index, "source_label": str(label)})
        elif classification == "UNMAPPED_SOURCE_LABEL":
            unmapped_labels.append({"index": index, "source_label": str(label)})

        immutable_id = (chunk.get("document_id") or chunk.get("source_id")
                        or chunk.get("regulation_id"))
        if not immutable_id:
            chunk_metadata_issues.append(f"chunk {index}: no immutable document/source ID")
        elif str(immutable_id) not in manifest_by_id:
            chunk_metadata_issues.append(
                f"chunk {index}: document/source ID {immutable_id} is not bound to a manifest record"
            )
        locator_fields = ("page", "page_number", "paragraph", "paragraph_label",
                          "paragraph_index", "source_locator")
        if not any(chunk.get(key) not in (None, "") for key in locator_fields):
            chunk_metadata_issues.append(f"chunk {index}: no page/paragraph locator")

    issues = bool(file_hash_mismatches or manifest_issues or ambiguous_kyc_labels or
                  chunk_metadata_issues or unmapped_labels or not pdf_hashes or
                  not manifest_by_id)
    return {
        "status": "NEEDS_SOURCE_REMEDIATION" if issues else "STRUCTURAL_PASS_ONLY",
        "pdf_count": len(pdf_hashes),
        "chunk_count": len(chunks),
        "manifest_document_count": len(manifest_by_id),
        "manifest_issues": manifest_issues,
        "ambiguous_kyc_labels": ambiguous_kyc_labels,
        "unmapped_source_labels": unmapped_labels,
        "file_hash_mismatches": file_hash_mismatches,
        "chunk_metadata_issues": chunk_metadata_issues,
        "mutates_chunks": False,
        "connects_to_chroma": False,
        "connects_to_neo4j": False,
        "limitations": [
            "A source label is not proof of document identity.",
            "A matching local hash does not independently prove official-source authenticity.",
            "The audit checks metadata presence, not legal applicability or semantic correctness.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunks", type=Path, default=Path("data/chunks.json"))
    parser.add_argument("--pdf-dir", type=Path, default=Path("data/regulations"))
    parser.add_argument("--manifest", type=Path, default=Path("data/regulations/source_manifest.json"))
    parser.add_argument("--out", type=Path, default=Path("results/source_provenance"))
    args = parser.parse_args()

    chunks = _read_json(args.chunks, [])
    manifest = _read_json(args.manifest, [])
    report = audit(args.pdf_dir, args.chunks, args.manifest)
    args.out.mkdir(parents=True, exist_ok=True)

    label_counts = Counter(
        str(row.get("source", row.get("regulation_id", "")))
        for row in chunks if isinstance(row, dict)
    )
    label_rows = []
    for label, count in sorted(label_counts.items(), key=lambda item: item[0].lower()):
        document_id, classification = classify_source(label)
        label_rows.append({
            "source_label": label, "chunk_count": count,
            "candidate_document_id": document_id,
            "classification": classification,
            "edition_verified": False, "source_sha256_bound": False,
        })

    pdf_rows = []
    if args.pdf_dir.exists():
        for pdf in sorted(args.pdf_dir.rglob("*.pdf")):
            pdf_rows.append({
                "filename": str(pdf.relative_to(args.pdf_dir)),
                "size_bytes": pdf.stat().st_size, "sha256": sha256_file(pdf),
                "document_id": "", "official_source_url": "",
                "publication_date": "", "edition_verified": False,
                "note": "Hash inventory only; bind manually to an official source manifest record.",
            })

    summary = {
        "audit_type": "READ_ONLY_SOURCE_PROVENANCE_INVENTORY",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        **report,
        "chunks_path": str(args.chunks),
        "manifest_path": str(args.manifest),
        "pdf_directory": str(args.pdf_dir),
        "source_label_count": len(label_rows),
        "source_label_status_counts": dict(Counter(row["classification"] for row in label_rows)),
        "source_corpus_modified": False,
    }
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (args.out / "source_labels.json").write_text(json.dumps(label_rows, indent=2), encoding="utf-8")
    (args.out / "pdf_hash_inventory.json").write_text(json.dumps(pdf_rows, indent=2), encoding="utf-8")
    with (args.out / "source_labels.csv").open("w", newline="", encoding="utf-8") as stream:
        fields = ["source_label", "chunk_count", "candidate_document_id", "classification",
                  "edition_verified", "source_sha256_bound"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(label_rows)
    print(json.dumps(summary, indent=2))
    print(f"Reports written to {args.out}; source corpus was not modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
