"""Offline unit tests for temporal registry, scope gate and citation screening."""
from datetime import date

from ml.regulation_registry import (
    applicable_version, institution_applies, status_as_of,
)
from ml.citation_validation import validate_answer_support


def test_kyc_edition_changes_on_effective_date():
    assert applicable_version("rbi_kyc_2016", date(2025, 11, 27)) == "rbi_kyc_2016"
    assert applicable_version("rbi_kyc_2016", date(2025, 11, 28)) == "rbi_kyc_2025"
    assert status_as_of("rbi_kyc_2016", date(2025, 11, 28)).status == "superseded"


def test_fraud_edition_changes_on_effective_date():
    assert applicable_version("rbi_fraud_2024", date(2026, 7, 30)) == "rbi_fraud_2024"
    assert applicable_version("rbi_fraud_2024", date(2026, 7, 31)) == "rbi_fraud_2026"


def test_dpdp_phased_commencement_is_not_guessed():
    assert applicable_version("dpdp_2023", date(2026, 12, 7)) is None
    assert status_as_of("dpdp_2023", date(2026, 12, 7)).status == "unknown"


def test_commercial_bank_scope_is_enforced():
    assert institution_applies("rbi_kyc_2025", "commercial_bank")
    assert not institution_applies("rbi_kyc_2025", "sfb")
    assert not institution_applies("rbi_kyc_2025", "payments_bank")
    assert not institution_applies("rbi_kyc_2025", "nbfc")


def test_fraud_2026_scope_is_commercial_banks_only():
    assert institution_applies("rbi_fraud_2026", "commercial_bank")
    assert not institution_applies("rbi_fraud_2026", "sfb")


def test_citation_validator_flags_unsupported_claim_sentence():
    result = validate_answer_support(
        "The Act requires notice. Every bank must file Form X within 48 hours.",
        "The Act requires notice to the data principal describing the personal data and purpose.",
    )
    assert result["checked_claims"] == 2
    assert result["unsupported_claims"]
    assert result["method"] == "lexical_overlap_screen"


def test_empty_citation_evidence_is_not_supported():
    result = validate_answer_support("A legal obligation applies.", "")
    assert not result["is_lexically_supported"]
    assert len(result["unsupported_claims"]) == 1
