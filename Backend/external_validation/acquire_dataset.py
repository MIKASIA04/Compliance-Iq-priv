"""Acquire and audit the public Mendeley dataset without touching project data.

Usage (from Backend/):
    python -m external_validation.acquire_dataset

The script downloads only DOI 10.17632/wsc4tkgk26.1 into
external_validation/data/raw/. It never reads or writes Backend/dataset,
Backend/ml/*.pkl, Neo4j, or ChromaDB.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import time
import zipfile
from pathlib import Path
from urllib.parse import urlparse

import requests

DATASET_ID = "wsc4tkgk26"
VERSION = 1
DOI = "10.17632/wsc4tkgk26.1"
API_ROOT = "https://api.data.mendeley.com"
ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
EXTRACTED = RAW / "archive_contents"
MANIFEST = ROOT / "source_manifest.json"
TIMEOUT = (15, 90)
MAX_ARCHIVE_BYTES = 2 * 1024 * 1024 * 1024


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def get_json(session: requests.Session, url: str) -> dict:
    response = session.get(url, timeout=TIMEOUT)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict):
        raise RuntimeError(f"Unexpected JSON response from {url}")
    return payload


def safe_extract(archive: Path, destination: Path) -> list[Path]:
    destination_resolved = destination.resolve()
    extracted: list[Path] = []
    with zipfile.ZipFile(archive) as zf:
        bad_member = zf.testzip()
        if bad_member:
            raise RuntimeError(f"ZIP CRC check failed for {bad_member}")
        for info in zf.infolist():
            member = Path(info.filename)
            if member.is_absolute() or ".." in member.parts:
                raise RuntimeError(f"Unsafe ZIP member path: {info.filename}")
            target = (destination / member).resolve()
            if target != destination_resolved and destination_resolved not in target.parents:
                raise RuntimeError(f"ZIP member escapes extraction directory: {info.filename}")
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, target.open("wb") as dst:
                while True:
                    chunk = src.read(1024 * 1024)
                    if not chunk:
                        break
                    dst.write(chunk)
            extracted.append(target)
    return extracted


def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    if any(RAW.iterdir()):
        raise RuntimeError(
            f"{RAW} is not empty. Refusing to overwrite existing raw data. "
            "Move or archive it manually before retrying."
        )

    session = requests.Session()
    session.headers.update({
        "User-Agent": "ComplianceIQ-External-Validation/1.0",
        "Accept": "application/json",
    })

    dataset_url = f"{API_ROOT}/datasets/{DATASET_ID}?version={VERSION}"
    metadata = get_json(session, dataset_url)

    # Mendeley exposes archive status and its signed download URL separately.
    zip_url = f"{API_ROOT}/datasets/{DATASET_ID}/zip?version={VERSION}"
    archive_meta = get_json(session, zip_url)
    status = str(archive_meta.get("status", "")).upper()
    if status not in {"COMPLETED", "COMPLETE", "READY", "AVAILABLE"}:
        raise RuntimeError(
            "Mendeley archive is not ready for download "
            f"(status={status or 'unspecified'}). Retry later; no data was downloaded."
        )

    download_url = archive_meta.get("url")
    if not isinstance(download_url, str) or not download_url.startswith("https://"):
        raise RuntimeError("Mendeley did not provide a valid HTTPS archive URL.")

    expected_size = archive_meta.get("size")
    if isinstance(expected_size, int) and expected_size > MAX_ARCHIVE_BYTES:
        raise RuntimeError(f"Archive exceeds configured size limit: {expected_size} bytes.")

    archive_path = RAW / f"{DATASET_ID}_v{VERSION}.zip"
    with session.get(download_url, stream=True, timeout=TIMEOUT) as response:
        response.raise_for_status()
        content_length = response.headers.get("Content-Length")
        if content_length and int(content_length) > MAX_ARCHIVE_BYTES:
            raise RuntimeError("Archive exceeds configured download size limit.")
        total = 0
        with archive_path.open("xb") as output:
            for chunk in response.iter_content(chunk_size=1024 * 1024):
                if not chunk:
                    continue
                total += len(chunk)
                if total > MAX_ARCHIVE_BYTES:
                    raise RuntimeError("Archive exceeded configured download size limit.")
                output.write(chunk)

    if isinstance(expected_size, int) and total != expected_size:
        raise RuntimeError(f"Archive size mismatch: expected {expected_size}, received {total}.")

    archive_hash = sha256_file(archive_path)
    expected_hash = archive_meta.get("sha256_hash")
    if expected_hash and archive_hash.lower() != str(expected_hash).lower():
        raise RuntimeError("Archive SHA-256 does not match Mendeley archive metadata.")

    extracted = safe_extract(archive_path, EXTRACTED)
    file_records = []
    for path in sorted(extracted):
        file_records.append({
            "relative_path": str(path.relative_to(ROOT)),
            "size_bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        })

    manifest = {
        "dataset": {
            "title": metadata.get("name") or metadata.get("title"),
            "dataset_id": DATASET_ID,
            "version": VERSION,
            "doi": DOI,
            "landing_page": f"https://data.mendeley.com/datasets/{DATASET_ID}/{VERSION}",
            "licence": "CC BY 4.0 (publisher-reported; verify in metadata)",
            "publisher_metadata": metadata,
        },
        "archive": {
            "filename": archive_path.name,
            "size_bytes": total,
            "sha256": archive_hash,
            "publisher_sha256": expected_hash,
        },
        "files": file_records,
        "acquisition": {
            "method": "Mendeley Data public API",
            "api_metadata_endpoint": dataset_url,
            "api_archive_endpoint": zip_url,
        },
        "note": "Publisher metadata and archive checksums recorded; synthetic data, not real bank transactions.",
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Downloaded and extracted {len(extracted)} files to {EXTRACTED}")
    print(f"Archive SHA-256: {archive_hash}")
    print(f"Manifest: {MANIFEST}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"External dataset acquisition failed safely: {exc}", file=sys.stderr)
        raise SystemExit(1)
