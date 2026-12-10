"""Tests for isolated KYC 2025 corpus preparation; no live stores are used."""
import importlib.util
from pathlib import Path

MODULE = Path(__file__).with_name("build_kyc_2025_offline_corpus.py")
SPEC = importlib.util.spec_from_file_location("build_kyc_2025_offline_corpus", MODULE)
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


VALID_SOURCE = """
Reserve Bank of India (Commercial Banks – Know Your Customer) Directions, 2025
Updated as on December 29, 2025

3. Applicability
These Directions shall apply to Commercial Banks.

65. Central KYC Records Registry
(1) Every bank shall upload KYC records.
"""


def test_rejects_legacy_2016_source():
    legacy = VALID_SOURCE.replace("Directions, 2025", "Master Direction, 2016")
    try:
        builder.build_records(legacy)
    except ValueError as exc:
        assert "2025 Directions title" in str(exc)
    else:
        raise AssertionError("2016 KYC text must not be accepted as 2025 source")


def test_rejects_wrong_consolidated_version():
    stale = VALID_SOURCE.replace(
        "Updated as on December 29, 2025",
        "Updated as on August 14, 2025",
    )
    try:
        builder.build_records(stale)
    except ValueError as exc:
        assert "29 December 2025 base consolidated page" in str(exc)
    else:
        raise AssertionError("stale consolidated text must not be accepted")


def test_records_are_versioned_and_isolated():
    records = builder.build_records(VALID_SOURCE)
    assert records
    assert all(row["source_id"] == "rbi_kyc_commercial_banks_2025" for row in records)
    assert all(row["source_version"] == "base_consolidated_updated_2025-12-29_with_separate_amendment_overlays_through_2026-11-27" for row in records)
    assert all(row["validation_status"] == "source_text_ingested_offline_not_legal_adjudication" for row in records)
    assert all("text_sha256" in row and len(row["text_sha256"]) == 64 for row in records)
    assert all(row["paragraph_index"] >= 1 for row in records)
    assert all(row["chunk_id"].startswith("rbi_kyc_cb_2025_") for row in records)
