"""Offline safety tests for regulatory extraction and vector-store preflight."""
import sys
import types

import pytest

from ml import extract_regulations as extractor
from ml import build_vectorstore as vectorstore


REQUIRED = [
    "dpdp_2023.pdf", "pmla_2002.pdf", "rbi_kyc_2016.pdf",
    "rbi_kyc_2025.pdf", "rbi_fraud_2024.pdf", "rbi_fraud_2026.pdf",
]


def test_vectorstore_maps_exact_rbi_kyc_sources_separately():
    rows = vectorstore.prepare_chunks([
        {"text": "legacy", "source": "RBI Master Direction - KYC 2016"},
        {"text": "commercial banks", "source": "RBI (Commercial Banks - KYC) Directions 2025"},
    ])
    assert [row["regulation_id"] for row in rows] == [
        "rbi_kyc_2016", "rbi_kyc_2025"
    ]


def test_vectorstore_rejects_ambiguous_or_unknown_sources_before_build():
    with pytest.raises(ValueError, match="stopped before changing ChromaDB"):
        vectorstore.prepare_chunks([
            {"text": "unknown", "source": "RBI KYC Direction"}
        ])


def test_vectorstore_rejects_noncanonical_explicit_id():
    with pytest.raises(ValueError, match="not in canonical registry"):
        vectorstore.prepare_chunks([
            {"text": "bad", "source": "Pmla 2002", "regulation_id": "pmla_fake"}
        ])


def test_extraction_fails_if_any_required_pdf_missing(monkeypatch):
    fake_pypdf = types.SimpleNamespace(PdfReader=object)
    monkeypatch.setitem(sys.modules, "pypdf", fake_pypdf)
    monkeypatch.setattr(extractor.os, "listdir", lambda _path: REQUIRED[:-1])
    with pytest.raises(RuntimeError, match="Missing required regulation PDFs"):
        extractor.extract_from_pdfs()


def test_extraction_fails_if_required_pdf_is_unreadable(monkeypatch):
    class BrokenReader:
        def __init__(self, _path):
            raise OSError("corrupt PDF")

    fake_pypdf = types.SimpleNamespace(PdfReader=BrokenReader)
    monkeypatch.setitem(sys.modules, "pypdf", fake_pypdf)
    monkeypatch.setattr(extractor.os, "listdir", lambda _path: REQUIRED)
    monkeypatch.setattr(extractor.os.path, "join", lambda *_parts: "fixture.pdf")
    with pytest.raises(RuntimeError, match="Failed to extract required PDF"):
        extractor.extract_from_pdfs()


def test_chunk_text_does_not_claim_verified_legal_status():
    chunks = extractor.chunk_text("A " * 30, "Fixture")
    assert chunks
    assert chunks[0]["status"] == "unverified"
