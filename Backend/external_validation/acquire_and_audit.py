#!/usr/bin/env python3
"""Acquire and audit the versioned Mendeley external-validation dataset.

Only writes beneath Backend/external_validation. It never reads the protected
internal dataset, loads model artifacts, or connects to Neo4j/ChromaDB.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

DATASET_ID = 'wsc4tkgk26'
VERSION = 1
DOI = '10.17632/wsc4tkgk26.1'
API = 'https://api.data.mendeley.com'
ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'data' / 'raw'
REPORTS = ROOT / 'results'
MAX_ARCHIVE_BYTES = 2 * 1024 * 1024 * 1024

def api_headers() -> dict:
    headers = {'Accept': 'application/json', 'User-Agent': 'ComplianceIQ-ExternalValidation/1.0'}
    token = os.getenv('MENDELEY_ACCESS_TOKEN', '').strip()
    if token:
        headers['Authorization'] = f'Bearer {token}'
    return headers

def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=api_headers())
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.load(response)

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()

def acquire(wait_seconds: int) -> Path:
    if not os.getenv('MENDELEY_ACCESS_TOKEN', '').strip():
        raise RuntimeError('Mendeley public dataset API requests require OAuth2 according to the current API documentation. Set MENDELEY_ACCESS_TOKEN after registering an API client, or download the versioned archive manually from the official dataset page and run the audit action.')
    RAW.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    metadata_url = f'{API}/datasets/{DATASET_ID}?version={VERSION}&fields=*'
    metadata = get_json(metadata_url)
    archive_url = f'{API}/datasets/{DATASET_ID}/zip?version={VERSION}'
    deadline = time.monotonic() + wait_seconds
    archive_meta = get_json(archive_url)
    while archive_meta.get('status') == 'IN_PROGRESS' and time.monotonic() < deadline:
        time.sleep(10)
        archive_meta = get_json(archive_url)
    if archive_meta.get('status') != 'COMPLETED' or not archive_meta.get('url'):
        raise RuntimeError(f'Archive is not ready. Mendeley response: {archive_meta}')
    archive_path = RAW / f'mendeley_{DATASET_ID}_v{VERSION}.zip'
    if archive_path.exists():
        raise FileExistsError(f'Archive already exists; refusing to overwrite: {archive_path}')
    if isinstance(archive_meta.get('size'), int) and archive_meta['size'] > MAX_ARCHIVE_BYTES:
        raise RuntimeError('Mendeley archive exceeds the configured 2 GiB size limit.')
    request = urllib.request.Request(archive_meta['url'], headers={'User-Agent': 'ComplianceIQ-ExternalValidation/1.0'})
    total = 0
    try:
        with urllib.request.urlopen(request, timeout=180) as response, archive_path.open('xb') as out:
            content_length = response.headers.get('Content-Length')
            if content_length and int(content_length) > MAX_ARCHIVE_BYTES:
                raise RuntimeError('Mendeley archive exceeds the configured 2 GiB size limit.')
            while True:
                block = response.read(1024 * 1024)
                if not block:
                    break
                total += len(block)
                if total > MAX_ARCHIVE_BYTES:
                    raise RuntimeError('Mendeley archive exceeded the configured 2 GiB size limit.')
                out.write(block)
        if isinstance(archive_meta.get('size'), int) and total != archive_meta['size']:
            raise RuntimeError('Downloaded archive size does not match Mendeley metadata.')
    except Exception:
        archive_path.unlink(missing_ok=True)
        raise
    actual_hash = sha256_file(archive_path)
    expected_hash = archive_meta.get('sha256_hash')
    if expected_hash and actual_hash.lower() != expected_hash.lower():
        archive_path.unlink(missing_ok=True)
        raise RuntimeError('Downloaded archive SHA-256 does not match Mendeley metadata; deleted the invalid download.')
    manifest = {
        'dataset_title': metadata.get('name') or metadata.get('title'),
        'dataset_id': DATASET_ID, 'version': VERSION, 'doi': DOI,
        'landing_page': f'https://data.mendeley.com/datasets/{DATASET_ID}/{VERSION}',
        'metadata_api': metadata_url, 'archive_metadata': archive_meta,
        'downloaded_at_utc': datetime.now(timezone.utc).isoformat(),
        'archive_path': str(archive_path.relative_to(ROOT)),
        'archive_bytes': archive_path.stat().st_size,
        'archive_sha256': actual_hash,
        'publisher_sha256': expected_hash,
        'metadata_snapshot': metadata,
    }
    (REPORTS / 'source_manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'Downloaded: {archive_path}')
    print(f'SHA-256: {actual_hash}')
    return archive_path

def safe_member_name(name: str) -> bool:
    p = PurePosixPath(name)
    return not p.is_absolute() and '..' not in p.parts and not name.startswith('/')

def audit(archive_path: Path) -> dict:
    report = {'archive': str(archive_path), 'archive_sha256': sha256_file(archive_path), 'files': [], 'warnings': []}
    with zipfile.ZipFile(archive_path) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise RuntimeError(f'ZIP CRC check failed for {bad_member}')
        for info in archive.infolist():
            if info.is_dir():
                continue
            if not safe_member_name(info.filename):
                raise RuntimeError(f'Unsafe archive member path: {info.filename}')
            entry = {'filename': info.filename, 'bytes': info.file_size, 'compressed_bytes': info.compress_size}
            if info.filename.lower().endswith('.csv'):
                with archive.open(info, 'r') as raw:
                    import io
                    text_stream = io.TextIOWrapper(raw, encoding='utf-8-sig', errors='replace', newline='')
                    reader = csv.DictReader(text_stream)
                    entry['columns'] = reader.fieldnames or []
                    row_count = 0
                    missing = {name: 0 for name in (reader.fieldnames or [])}
                    for row in reader:
                        row_count += 1
                        for name in missing:
                            if row.get(name) is None or not str(row.get(name)).strip():
                                missing[name] += 1
                    entry['rows'] = row_count
                    entry['missing_values'] = missing
            report['files'].append(entry)
    report['audited_at_utc'] = datetime.now(timezone.utc).isoformat()
    report['file_count'] = len(report['files'])
    (REPORTS / 'data_audit.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return report

def main() -> int:
    parser = argparse.ArgumentParser(description='Acquire and audit Mendeley external validation data.')
    parser.add_argument('action', choices=['download', 'audit', 'all'])
    parser.add_argument('--wait-seconds', type=int, default=300)
    parser.add_argument('--archive', type=Path)
    args = parser.parse_args()
    try:
        archive = args.archive or RAW / f'mendeley_{DATASET_ID}_v{VERSION}.zip'
        if args.action in {'download', 'all'}:
            archive = acquire(args.wait_seconds)
        if args.action in {'audit', 'all'}:
            if not archive.is_file():
                raise FileNotFoundError(f'Archive not found: {archive}. Run the download action first.')
            audit(archive)
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, RuntimeError, zipfile.BadZipFile) as exc:
        print(f'External dataset acquisition/audit failed: {exc}', file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
