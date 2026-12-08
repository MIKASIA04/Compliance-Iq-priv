"""Offline unit tests for temporal registry and citation screening."""
from datetime import date
from ml.regulation_registry import applicable_version, institution_applies, status_as_of
from ml.citation_validation import validate_answer_support


def test_kyc_edition_boundary():
    assert applicable_version("rbi_kyc_2016", date(2025, 11, 27)) == "rbi_kyc_2016"
    assert applicable_version("rbi_kyc_2016", date(2025, 11, 28)) is None
    assert status_as_of("rbi_kyc_2016", date(2025, 11, 28)).status == "unknown"


def test_fraud_edition_boundary():
    assert applicable_version("rbi_fraud_2024", date(2026, 7, 30), "commercial_bank") == "rbi_fraud_2024"
    assert applicable_version("rbi_fraud_2024", date(2026, 7, 31), "commercial_bank") == "rbi_fraud_2026"


def test_dpdp_phases_fail_closed():
    assert applicable_version("dpdp_2023", date(2026, 12, 7)) is None
    assert status_as_of("dpdp_2023", date(2026, 12, 7)).status == "unknown"


def test_commercial_bank_scope():
    assert institution_applies("rbi_kyc_2025", "commercial_bank")
    assert not institution_applies("rbi_kyc_2025", "sfb")
    assert not institution_applies("rbi_kyc_2025", "payments_bank")
    assert not institution_applies("rbi_kyc_2025", "nbfc")


def test_fraud_2026_scope():
    assert institution_applies("rbi_fraud_2026", "commercial_bank")
    assert not institution_applies("rbi_fraud_2026", "sfb")


def test_citation_screen_flags_weak_sentence():
    result = validate_answer_support(
        "The Act requires notice. Every bank must file Form X within 48 hours.",
        "The Act requires notice to the data principal describing personal data and purpose.",
    )
    assert result["checked_claims"] == 2
    assert result["unsupported_claims"]


def test_empty_evidence_is_not_supported():
    result = validate_answer_support("A legal obligation applies.", "")
    assert not result["is_lexically_supported"]
    assert len(result["unsupported_claims"]) == 1


def test_historical_version_is_selected_before_replacement():
    assert applicable_version("rbi_kyc_2025", date(2025, 11, 27)) == "rbi_kyc_2016"
    assert applicable_version("rbi_kyc_2025", date(2025, 11, 28), "commercial_bank") == "rbi_kyc_2025"


def test_fraud_2024_applies_to_sfb_before_commercial_bank_2026_edition():
    assert institution_applies("rbi_fraud_2024", "sfb")
    assert not institution_applies("rbi_fraud_2026", "sfb")


def test_unknown_institution_does_not_match_restricted_scope():
    assert not institution_applies("rbi_kyc_2025", "")
    assert not institution_applies("rbi_kyc_2025", "unknown_entity")



def test_claim_level_citation_completeness_and_source_mapping():
    result = validate_answer_support(
        "The Act requires notice [DPDP Act — Section 5]. "
        "Every bank must file Form X within 48 hours [RBI KYC — Section 10].",
        "The Act requires notice to the data principal describing personal data and purpose.",
        evidence_by_citation={
            "DPDP Act — Section 5": "The Act requires notice to the data principal describing personal data and purpose.",
            "RBI KYC — Section 10": "A regulated entity shall verify identity using officially valid documents.",
        },
    )
    assert result["checked_claims"] == 2
    assert result["citation_complete"]
    assert not result["all_citations_mapped"] is False
    assert result["unsupported_claims"]
    assert result["claim_checks"][0]["citation_checks"][0]["supported_lexically"]
    assert not result["claim_checks"][1]["citation_checks"][0]["supported_lexically"]


def test_every_citation_must_map_even_when_another_citation_maps():
    result = validate_answer_support(
        "The Act requires notice [DPDP Act — Section 5] [Unknown Circular].",
        "The Act requires notice to the data principal describing personal data and purpose.",
        evidence_by_citation={
            "DPDP Act — Section 5": "The Act requires notice to the data principal describing personal data and purpose.",
        },
    )
    assert not result["all_citations_mapped"]
    assert result["unmapped_citation_items"] == [{
        "claim": "The Act requires notice [DPDP Act — Section 5] [Unknown Circular].",
        "citation": "Unknown Circular",
    }]


def test_claim_without_citation_is_flagged():
    result = validate_answer_support(
        "The Act requires notice.",
        "The Act requires notice to the data principal.",
    )
    assert not result["citation_complete"]
    assert result["claims_missing_citations"]


def test_unknown_citation_is_not_treated_as_supported():
    result = validate_answer_support(
        "A bank must file a report [Unknown Circular].",
        "A bank shall maintain records of transactions.",
        evidence_by_citation={"PMLA": "A bank shall maintain records of transactions."},
    )
    assert not result["all_citations_mapped"]
    assert result["unsupported_claims"]



def test_kyc_supersession_is_limited_to_commercial_banks():
    assert applicable_version(
        "rbi_kyc_2016", date(2025, 11, 28), "commercial_bank"
    ) == "rbi_kyc_2025"
    assert applicable_version(
        "rbi_kyc_2016", date(2025, 11, 28), "sfb"
    ) == "rbi_kyc_sfb_2025"
    assert status_as_of(
        "rbi_kyc_2016", date(2025, 11, 28), "sfb"
    ).status == "superseded"


def test_kyc_scope_unknown_does_not_assume_commercial_bank_replacement():
    # Unknown institution labels are withheld rather than guessed into an entity class.
    assert applicable_version(
        "rbi_kyc_2016", date(2025, 11, 28), "unknown_entity"
    ) is None


def test_missing_institution_does_not_assume_restricted_successor_scope():
    # The 2025 KYC instrument is scoped to commercial banks; absent entity metadata
    # must not silently apply it to every regulated institution.
    assert applicable_version("rbi_kyc_2016", date(2025, 12, 1)) is None
    assert status_as_of("rbi_kyc_2016", date(2025, 12, 1)).status == "unknown"
    assert applicable_version("rbi_kyc_2025", date(2025, 12, 1)) is None


def test_retrieved_commercial_bank_kyc_chunk_does_not_apply_to_sfb():
    assert applicable_version(
        "rbi_kyc_2025", date(2025, 12, 1), "sfb"
    ) is None
    assert applicable_version(
        "rbi_kyc_sfb_2025", date(2025, 12, 1), "sfb"
    ) == "rbi_kyc_sfb_2025"


def test_retrieved_2025_kcy_chunk_is_withheld_for_unknown_institution():
    assert applicable_version(
        "rbi_kyc_2025", date(2025, 12, 1), "unknown_entity"
    ) is None



def test_kyc_2025_successors_match_separate_rbi_institution_classes():
    cases = {
        "commercial_bank": "rbi_kyc_2025",
        "sfb": "rbi_kyc_sfb_2025",
        "payments_bank": "rbi_kyc_payments_2025",
        "lab": "rbi_kyc_lab_2025",
        "rrb": "rbi_kyc_rrb_2025",
        "urban_cooperative_bank": "rbi_kyc_ucb_2025",
        "rural_cooperative_bank": "rbi_kyc_rcb_2025",
        "nbfc": "rbi_kyc_nbfc_2025",
        "aifi": "rbi_kyc_aifi_2025",
        "arc": "rbi_kyc_arc_2025",
    }
    for institution, expected in cases.items():
        assert applicable_version(
            "rbi_kyc_2016", date(2025, 12, 1), institution
        ) == expected


def test_kyc_2025_successor_scopes_do_not_cross_apply():
    assert not institution_applies("rbi_kyc_sfb_2025", "commercial_bank")
    assert not institution_applies("rbi_kyc_payments_2025", "sfb")
    assert not institution_applies("rbi_kyc_lab_2025", "payments_bank")
    assert not institution_applies("rbi_kyc_rrb_2025", "lab")
    assert not institution_applies("rbi_kyc_ucb_2025", "rural_cooperative_bank")
    assert not institution_applies("rbi_kyc_rcb_2025", "urban_cooperative_bank")
    assert not institution_applies("rbi_kyc_nbfc_2025", "aifi")
    assert not institution_applies("rbi_kyc_aifi_2025", "nbfc")
    assert not institution_applies("rbi_kyc_arc_2025", "nbfc")


def test_generic_cooperative_bank_label_is_not_guessed():
    assert applicable_version(
        "rbi_kyc_2016", date(2025, 12, 1), "cooperative_bank"
    ) is None
