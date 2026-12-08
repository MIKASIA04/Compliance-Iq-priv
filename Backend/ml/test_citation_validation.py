"""Offline tests for claim-level citation screening; no external services."""
from ml.citation_validation import validate_answer_support


def test_claim_without_citation_is_flagged():
    result = validate_answer_support(
        "The Act requires notice.",
        "The Act requires notice to the data principal describing personal data and purpose.",
    )
    assert not result["citation_complete"]
    assert result["claims_missing_citations"]


def test_each_citation_must_map_to_its_own_evidence():
    result = validate_answer_support(
        "The Act requires notice [DPDP Act — Section 5] [Unknown Circular].",
        "The Act requires notice to the data principal describing personal data and purpose.",
        evidence_by_citation={
            "DPDP Act — Section 5": "The Act requires notice to the data principal describing personal data and purpose.",
        },
    )
    assert not result["all_citations_mapped"]
    assert result["unmapped_citation_items"][0]["citation"] == "Unknown Circular"


def test_weak_cited_claim_is_not_lexically_supported():
    result = validate_answer_support(
        "Every bank must file Form X within 48 hours [RBI KYC — Section 10].",
        "",
        evidence_by_citation={
            "RBI KYC — Section 10": "A regulated entity shall verify identity using officially valid documents.",
        },
    )
    assert result["citation_complete"]
    assert not result["unsupported_claims"] == []
    assert not result["claim_checks"][0]["citation_checks"][0]["supported_lexically"]


def test_partially_unmapped_citations_flag_claim_as_unmapped():
    result = validate_answer_support(
        "The Act requires notice [DPDP Act — Section 5] [Unknown Circular].",
        "The Act requires notice to the data principal describing personal data and purpose.",
        evidence_by_citation={
            "DPDP Act — Section 5": "The Act requires notice to the data principal describing personal data and purpose.",
        },
    )
    assert result["claims_with_unmapped_citations"]
