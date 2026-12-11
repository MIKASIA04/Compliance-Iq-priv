"""Fetch and preserve the current official RBI Commercial Banks KYC source.

Outputs are restricted to Backend/data/eval/kyc_2025_commercial_banks_offline/.
Never modifies live chunks.json, ChromaDB, Neo4j, IFCB-10K or model artifacts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable

SOURCE_URL = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141"
OUTPUT_ROOT = Path("data/eval/kyc_2025_commercial_banks_offline").resolve()
REQUIRED_TEXT_MARKERS = (
    "commercial banks",
    "directions, 2025",
    "updated as on november 27, 2026",
    "debit hold",
    "highly suspicious account",
    "highly suspicious transaction",
    "money mule account",
)
DATE_MARKER = re.compile(
    r"(?:july\s+1,?\s+2027|1st\s+july,?\s+2027|1\s+july\s+2027)",
    re.IGNORECASE,
)


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links: list[dict[str, str]] = []
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            self.links.append({"href": self._href, "text": " ".join(self._text).strip()})
            self._href = None
            self._text = []


def _normalise(value: str) -> str:
    return re.sub(r"\s+", " ", value).casefold()


def select_pdf_link(links: Iterable[dict[str, str]]) -> str:
    """Select only a PDF link explicitly associated with the Commercial Banks KYC title."""
    candidates = []
    for link in links:
        href = (link.get("href") or "").strip()
        label = link.get("text") or ""
        joined = _normalise(href + " " + label)
        is_pdf = ".pdf" in href.casefold() or "application/pdf" in joined
        is_target = "commercial banks" in joined and "know your customer" in joined
        if is_pdf and is_target:
            candidates.append(href)
    if len(candidates) != 1:
        raise ValueError(
            "Expected exactly one official Commercial Banks KYC PDF link; "
            f"found {len(candidates)} candidates: {candidates[:10]}"
        )
    return candidates[0]


def validate_extracted_text(text: str) -> None:
    normalized = _normalise(text)
    missing = [marker for marker in REQUIRED_TEXT_MARKERS if marker not in normalized]
    if not DATE_MARKER.search(normalized):
        missing.append("SOP commencement date (1 July 2027 or equivalent)")
    if missing:
        raise ValueError(
            "Downloaded RBI document did not pass current-edition content gate; "
            "missing: " + ", ".join(missing)
        )


def extract_pdf(pdf_bytes: bytes) -> tuple[str, int]:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("Install pypdf to extract the official RBI PDF") from exc
    import io

    reader = PdfReader(io.BytesIO(pdf_bytes), strict=True)
    if reader.is_encrypted:
        raise ValueError("Encrypted RBI PDF is not accepted")
    pages = [(page.extract_text() or "") for page in reader.pages]
    text = "\n\n".join(f"[PDF_PAGE {i}]\n{page}" for i, page in enumerate(pages, 1) if page.strip())
    if not text.strip():
        raise ValueError("No extractable text found in RBI PDF")
    validate_extracted_text(text)
    return text, len(pages)


def fetch(url: str, timeout: int = 45) -> tuple[bytes, str, dict[str, str]]:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ComplianceIQ-research-source-archive/1.0 (academic reproducibility)",
            "Accept": "text/html,application/pdf,*/*",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        body = response.read()
        return body, response.geturl(), dict(response.headers.items())


def build_snapshot(output_root: Path = OUTPUT_ROOT) -> dict:
    page_bytes, page_final_url, page_headers = fetch(SOURCE_URL)
    parser = LinkParser()
    parser.feed(page_bytes.decode("utf-8", errors="replace"))
    pdf_href = select_pdf_link(parser.links)
    from urllib.parse import urljoin
    pdf_url = urljoin(page_final_url, pdf_href)
    pdf_bytes, pdf_final_url, pdf_headers = fetch(pdf_url)
    text, page_count = extract_pdf(pdf_bytes)

    output_root = output_root.resolve()
    allowed_root = OUTPUT_ROOT.resolve()
    try:
        output_root.relative_to(allowed_root)
    except ValueError as exc:
        raise ValueError("Output must remain inside data/eval/kyc_2025_commercial_banks_offline/") from exc
    output_root.mkdir(parents=True, exist_ok=True)

    retrieved_at = datetime.now(timezone.utc).isoformat()
    pdf_path = output_root / "rbi_commercial_banks_kyc_2025_updated_2026-11-27.pdf"
    text_path = output_root / "rbi_commercial_banks_kyc_2025_updated_2026-11-27.txt"
    pdf_path.write_bytes(pdf_bytes)
    text_path.write_text(text, encoding="utf-8")

    from data.eval.build_kyc_2025_offline_corpus import build_records
    records = build_records(text)
    payload = {
        "corpus_type": "isolated_offline_evaluation_only",
        "live_corpus_modified": False,
        "neo4j_accessed": False,
        "chromadb_accessed": False,
        "source": {
            "title": "Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025",
            "document_id": "rbi_kyc_commercial_banks_2025",
            "base_identifier": "RBI/DOR/2025-26/169",
            "source_url": SOURCE_URL,
            "page_final_url": page_final_url,
            "pdf_url": pdf_url,
            "pdf_final_url": pdf_final_url,
            "updated_as_on": "2026-11-27",
            "retrieved_at_utc": retrieved_at,
            "page_etag": page_headers.get("ETag"),
            "pdf_etag": pdf_headers.get("ETag"),
            "pdf_last_modified": pdf_headers.get("Last-Modified"),
            "pdf_bytes": len(pdf_bytes),
            "pdf_sha256": hashlib.sha256(pdf_bytes).hexdigest(),
            "text_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
            "pdf_page_count": page_count,
        },
        "record_count": len(records),
        "records": records,
        "limitations": [
            "Content markers and the official RBI page link establish a strong source/version gate but do not replace independent legal review.",
            "PDF text extraction may not preserve visual reading order, tables, footnotes, or printed page labels.",
            "PDF page numbers are physical PDF page indices.",
            "The 27-Nov-2026 SOP commencement is 1-Jul-2027 or an earlier date selected by a bank; publication does not make it universally effective immediately.",
            "This isolated corpus does not update live chunks.json, ChromaDB, or Neo4j.",
        ],
    }
    (output_root / "source_snapshot.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (output_root / "chunks.json").write_text(
        json.dumps({"corpus_type": payload["corpus_type"], "records": records}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT_ROOT)
    args = parser.parse_args()
    payload = build_snapshot(args.output)
    print(json.dumps(payload["source"], indent=2))
    print(f"Created {payload['record_count']} isolated records; live stores were not accessed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
