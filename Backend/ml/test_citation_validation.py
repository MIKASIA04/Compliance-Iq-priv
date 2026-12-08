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

def test_ordinary_parenthetical_is_not_mistaken_for_a_citation():
    result = validate_answer_support(
        "The bank should review the customer profile (for example, address changes).",
        "The bank should review the customer profile and address changes.",
    )
    assert not result["citation_complete"]
    assert result["claims_missing_citations"]


def test_legal_parenthetical_reference_is_recognized():
    result = validate_answer_support(
        "The bank must preserve transaction records (PMLA, Section 12).",
        "The bank must preserve transaction records for five years under Section 12.",
        evidence_by_citation={
            "PMLA, Section 12": "The bank must preserve transaction records for five years under Section 12."
        },
    )
    assert result["citation_complete"]
    assert result["all_citations_mapped"]


def test_empty_answer_is_not_reported_as_fully_mapped():
    result = validate_answer_support("", "")
    assert not result["citation_complete"]
    assert not result["all_citations_mapped"]
    assert result["checked_claims"] == 0


def test_multiple_sentences_are_checked_independently():
    result = validate_answer_support(
        "The bank must verify identity [RBI KYC Section 10]. "
        "The bank must file Form X within 48 hours.",
        "The bank must verify identity using official documents.",
        evidence_by_citation={
            "RBI KYC Section 10": "The bank must verify identity using official documents."
        },
    )
    assert result["checked_claims"] == 2
    assert result["citation_complete"] is False
    assert len(result["claims_missing_citations"]) == 1


def test_abbreviations_do_not_split_into_false_claims():
    result = validate_answer_support(
        "Under Sec. 10, the bank must verify identity [RBI KYC].",
        "Under Section 10, the bank must verify identity using official documents.",
        evidence_by_citation={
            "RBI KYC": "Under Section 10, the bank must verify identity using official documents."
        },
    )
    assert result["checked_claims"] == 1
    assert result["citation_complete"]
