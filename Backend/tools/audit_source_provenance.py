#!/usr/bin/env python3
"""Read-only regulatory source provenance audit.

This tool never extracts PDFs, changes chunks, writes to ChromaDB/Neo4j, or
modifies the source corpus. It hashes files and reports metadata gaps only.
Run from Backend/: python tools/audit_source_provenance.py
Optional manifest: --manifest data/regulations/source_manifest.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGULATIONS = ROOT / "data" / "regulations"
DEFAULT_CHUNKS = ROOT / "data" / "chunks.json"
DEFAULT_MANIFEST = ROOT / "data" / "regulations" / "source_manifest.json"
DEFAULT_REPORT = ROOT / "results" / "source_provenance_audit.json"

GENERIC_KYC_LABELS = {
    "rbikycmasterdirection",
    "rbikyc",
    "rbikyc2016",
    "rbikyc2025",
    "rbikycmasterdirection2016",
    "rbikycmasterdirection2025",
}
REQUIRED_MANIFEST_FIELDS = (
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


def key(value: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").lower())


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def audit(regulations_dir: Path, chunks_path: Path, manifest_path: Path) -> dict:
    pdfs = sorted(regulations_dir.glob("*.pdf")) if regulations_dir.exists() else []
    chunks = load_json(chunks_path, [])
    manifest = load_json(manifest_path, [])
    if not isinstance(chunks, list):
        raise ValueError("chunks.json must contain a JSON array")
    if not isinstance(manifest, list):
        raise ValueError("source manifest must contain a JSON array")

    files = []
    for path in pdfs:
        files.append({
            "file": path.name,
            "bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        })

    manifest_by_file = {}
    manifest_errors = []
    for index, item in enumerate(manifest):
        if not isinstance(item, dict):
            manifest_errors.append(f"manifest entry {index} is not an object")
            continue
        missing = [field for field in REQUIRED_MANIFEST_FIELDS if not item.get(field)]
        if missing:
            manifest_errors.append(
                f"manifest entry {index} missing: {', '.join(missing)}"
            )
        source_file = item.get("source_file")
        if source_file:
            if source_file in manifest_by_file:
                manifest_errors.append(f"duplicate source_file mapping: {source_file}")
            manifest_by_file[source_file] = item

    file_hash_mismatches = []
    for name, item in manifest_by_file.items():
        local = next((row for row in files if row["file"] == name), None)
        if local is None:
            file_hash_mismatches.append(f"manifest file missing locally: {name}")
        elif item.get("source_file_sha256") and item["source_file_sha256"].lower() != local["sha256"]:
            file_hash_mismatches.append(f"SHA-256 mismatch: {name}")

    labels = {}
    chunk_issues = []
    for index, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            chunk_issues.append(f"chunk {index} is not an object")
            continue
        source = str(chunk.get("source") or "")
        labels[source] = labels.get(source, 0) + 1
        if not source:
            chunk_issues.append(f"chunk {index} has no source label")
        if not chunk.get("section"):
            chunk_issues.append(f"chunk {index} has no section label")
        if not any(chunk.get(field) for field in ("page", "paragraph", "section_locator")):
            chunk_issues.append(f"chunk {index} has no page/paragraph locator")
        if not any(chunk.get(field) for field in ("document_id", "source_id", "regulation_id")):
            chunk_issues.append(f"chunk {index} has no immutable document/source ID")
        if not chunk.get("text"):
            chunk_issues.append(f"chunk {index} has no text")

    normalized_labels = {key(label): label for label in labels}
    ambiguous_kyc_labels = [
        label for normalized, label in normalized_labels.items()
        if normalized in GENERIC_KYC_LABELS or
        ("kyc" in normalized and not any(token in normalized for token in ("commercialbanks", "paymentsbanks", "smallfinancebanks", "localareabanks", "regionalruralbanks")))
    ]

    manifest_ids = {item.get("document_id") for item in manifest if isinstance(item, dict)}
    chunk_regulation_ids = sorted({
        str(chunk.get("regulation_id"))
        for chunk in chunks if isinstance(chunk, dict) and chunk.get("regulation_id")
    })
    unregistered_ids = sorted(set(chunk_regulation_ids) - manifest_ids)

    blockers = []
    if not pdfs:
        blockers.append("No source PDFs found in data/regulations; no source hashes can be established.")
    if not manifest:
        blockers.append("No source_manifest.json found; official document identity and edition mappings are unverified.")
    if ambiguous_kyc_labels:
        blockers.append("Generic KYC chunk labels cannot distinguish instrument edition or regulated-entity scope.")
    if chunk_issues:
        blockers.append("Some chunks lack source/section/text metadata.")
    if manifest_errors:
        blockers.append("Manifest schema or duplicate mapping errors exist.")
    if file_hash_mismatches:
        blockers.append("Manifest source file/hash references do not match local PDFs.")
    if unregistered_ids:
        blockers.append("Chunk regulation_id values are absent from the source manifest.")

    return {
        "audit_type": "read_only_source_provenance",
        "mutates_source_files": False,
        "mutates_chunks": False,
        "connects_to_chroma": False,
        "connects_to_neo4j": False,
        "pdf_count": len(pdfs),
        "pdfs": files,
        "manifest_entry_count": len(manifest),
        "manifest_errors": manifest_errors,
        "file_hash_mismatches": file_hash_mismatches,
        "chunk_count": len(chunks),
        "chunk_source_label_counts": dict(sorted(labels.items())),
        "ambiguous_kyc_labels": sorted(set(ambiguous_kyc_labels)),
        "chunk_metadata_issues": chunk_issues,
        "chunk_regulation_ids": chunk_regulation_ids,
        "unregistered_regulation_ids": unregistered_ids,
        "blockers": blockers,
        "status": "PASS" if not blockers else "NEEDS_SOURCE_REMEDIATION",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regulations-dir", type=Path, default=DEFAULT_REGULATIONS)
    parser.add_argument("--chunks", type=Path, default=DEFAULT_CHUNKS)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--output", type=Path, default=DEFAULT_REPORT)
    args = parser.parse_args()

    report = audit(args.regulations_dir, args.chunks, args.manifest)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Source provenance audit: {report['status']}")
    print(f"PDFs: {report['pdf_count']} | chunks: {report['chunk_count']}")
    for blocker in report["blockers"]:
        print(f"- BLOCKER: {blocker}")
    print(f"Report: {args.output}")
    return 0 if report["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())
