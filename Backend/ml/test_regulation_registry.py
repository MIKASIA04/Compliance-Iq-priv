"""Pure offline regression tests for entity-scoped regulatory metadata."""
import pytest

from ml.regulation_registry import (
    ENTITY_TYPES, get_instrument, provision_effective_on,
    resolve_instruments, validate_registry,
)


def test_registry_schema_is_consistent():
    assert validate_registry() == []


def test_commercial_bank_fraud_successor_is_scoped():
    result = resolve_instruments("fraud_risk_management", "commercial_bank", "2026-08-01")
    states = {r["document_id"]: r["resolution_status"] for r in result["records"]}
    assert states["rbi_fraud_2024"] == "superseded"
    assert states["rbi_fraud_commercial_banks_2026"] == "effective"
    assert result["current_document_ids"] == ["rbi_fraud_commercial_banks_2026"]


@pytest.mark.parametrize(("entity", "successor"), [
    ("regional_rural_bank", "rbi_fraud_rrb_2026"),
    ("all_india_financial_institution", "rbi_fraud_aifi_2026"),
])
def test_rrb_and_aifi_have_separate_successors(entity, successor):
    result = resolve_instruments("fraud_risk_management", entity, "2026-08-01")
    states = {r["document_id"]: r["resolution_status"] for r in result["records"]}
    assert states["rbi_fraud_2024"] == "superseded"
    assert states[successor] == "effective"


@pytest.mark.parametrize(("entity", "expected"), [
    ("small_finance_bank", "rbi_fraud_sfb_2026"),
    ("payments_bank", "rbi_fraud_payments_banks_2026"),
    ("local_area_bank", "rbi_fraud_lab_2026"),
    ("urban_cooperative_bank", "rbi_fraud_ucb_2026"),
    ("rural_cooperative_bank", "rbi_fraud_rcb_2026"),
    ("non_bank_financial_company", "rbi_fraud_nbfc_2026"),
])
def test_non_commercial_entity_fraud_directions_are_entity_scoped(entity, expected):
    result = resolve_instruments("fraud_risk_management", entity, "2026-08-01")
    assert [record["document_id"] for record in result["records"]] == [expected]
    assert result["records"][0]["resolution_status"] == "effective"
    assert result["records"][0]["entity_scope"] == (entity,)
    # No SUPERSEDES edge is asserted until the 2024 predecessor clause is verified.
    assert result["records"][0].get("superseded_by") is None


def test_successor_does_not_apply_before_commencement():
    result = resolve_instruments("fraud_risk_management", "commercial_bank", "2026-07-30")
    states = {r["document_id"]: r["resolution_status"] for r in result["records"]}
    assert states == {"rbi_fraud_2024": "effective"}


def test_kyc_consolidated_update_is_not_commencement():
    result = resolve_instruments("kyc", "regional_rural_bank", "2026-12-01")
    record = result["records"][0]
    assert record["updated_as_of"] == "2026-11-27"
    assert record["effective_from"] is None
    assert record["resolution_status"] == "effective_date_unverified"
    assert result["current_document_ids"] == []
    assert result["review_required"]


@pytest.mark.parametrize(("entity", "expected"), [
    ("commercial_bank", "rbi_kyc_commercial_banks_2025"),
    ("small_finance_bank", "rbi_kyc_sfb_2025"),
    ("payments_bank", "rbi_kyc_payments_banks_2025"),
    ("local_area_bank", "rbi_kyc_lab_2025"),
    ("regional_rural_bank", "rbi_kyc_rrb_2025"),
    ("all_india_financial_institution", "rbi_kyc_aifi_2025"),
    ("urban_cooperative_bank", "rbi_kyc_ucb_2025"),
    ("rural_cooperative_bank", "rbi_kyc_rcb_2025"),
    ("non_bank_financial_company", "rbi_kyc_nbfc_2025"),
])
def test_kyc_resolves_to_entity_specific_edition(entity, expected):
    result = resolve_instruments("kyc", entity, "2026-12-01")
    assert [r["document_id"] for r in result["records"]] == [expected]


def test_unbound_source_artifacts_force_manual_review():
    result = resolve_instruments("fraud_risk_management", "commercial_bank", "2026-08-01")
    assert result["current_document_ids"] == ["rbi_fraud_commercial_banks_2026"]
    assert result["review_required"] is True
    assert "source_artifact_hash_or_retrieval_provenance_pending" in result["review_reasons"]


def test_unknown_entity_fails_closed():
    result = resolve_instruments("kyc", "unknown_bank_type", "2026-12-01")
    assert result["records"] == []
    assert result["review_required"]


def test_sop_default_effective_date_boundary():
    before = resolve_instruments("money_mule_debit_hold_sop", "regional_rural_bank", "2027-06-30")
    on = resolve_instruments("money_mule_debit_hold_sop", "regional_rural_bank", "2027-07-01")
    assert before["records"][0]["resolution_status"] == "not_yet_effective"
    assert on["records"][0]["resolution_status"] == "effective"


def test_verified_early_adoption_can_be_explicitly_supplied():
    effective = provision_effective_on(
        "rbi_kyc_sop_rrb_2026", "regional_rural_bank", bank_adoption_date="2027-03-01"
    )
    assert effective.isoformat() == "2027-03-01"
    result = resolve_instruments(
        "money_mule_debit_hold_sop", "regional_rural_bank", "2027-03-01",
        bank_adoption_date="2027-03-01",
    )
    assert result["records"][0]["resolution_status"] == "effective"


@pytest.mark.parametrize("date", ["2026-11-26", "2027-08-01"])
def test_bank_adoption_outside_valid_window_is_rejected(date):
    with pytest.raises(ValueError):
        provision_effective_on(
            "rbi_kyc_sop_rrb_2026", "regional_rural_bank", bank_adoption_date=date
        )


def test_lookup_returns_defensive_copy():
    record = get_instrument("rbi_fraud_2024")
    record["entity_scope"] = ()
    assert get_instrument("rbi_fraud_2024")["entity_scope"] == (
        "commercial_bank", "regional_rural_bank", "all_india_financial_institution"
    )


def test_supported_entity_taxonomy_is_explicit():
    assert "urban_cooperative_bank" in ENTITY_TYPES
    assert "regional_rural_bank" in ENTITY_TYPES


def test_aifi_kyc_update_date_and_reference_are_not_inferred():
    result = resolve_instruments("kyc", "all_india_financial_institution", "2026-01-01")
    record = result["records"][0]
    assert record["reference_number"] == "RBI/DOR/2025-26/335"
    assert record["updated_as_of"] == "2025-12-29"
    assert record["effective_from"] is None
    assert record["resolution_status"] == "effective_date_unverified"


def test_kyc_records_keep_entity_specific_official_source_urls():
    from ml.regulation_registry import INSTRUMENTS

    expected = {
        "rbi_kyc_commercial_banks_2025": "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141",
        "rbi_kyc_sfb_2025": "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13109",
        "rbi_kyc_payments_banks_2025": "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090",
        "rbi_kyc_lab_2025": "https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13064",
        "rbi_kyc_rrb_2025": "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13040",
        "rbi_kyc_aifi_2025": "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12969",
        "rbi_kyc_ucb_2025": "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014",
        "rbi_kyc_rcb_2025": "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12988",
        "rbi_kyc_nbfc_2025": "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12943",
    }
    assert {key: INSTRUMENTS[key]["source_url"] for key in expected} == expected


def test_validator_rejects_succession_scope_outside_predecessor(monkeypatch):
    import ml.regulation_registry as registry

    original = registry.SUCCESSION_RELATIONSHIPS
    monkeypatch.setattr(registry, "SUCCESSION_RELATIONSHIPS", original + ({
        "successor_document_id": "rbi_fraud_commercial_banks_2026",
        "predecessor_document_id": "rbi_fraud_2024",
        "relationship_type": "SUPERSEDES",
        "entity_scope": ("small_finance_bank",),
        "effective_from": "2026-07-31",
    },))
    assert "succession relationship exceeds predecessor/successor scope" in registry.validate_registry()


def test_validator_rejects_non_https_source(monkeypatch):
    import ml.regulation_registry as registry

    original = registry.INSTRUMENTS["rbi_kyc_rrb_2025"]["source_url"]
    monkeypatch.setitem(registry.INSTRUMENTS["rbi_kyc_rrb_2025"], "source_url", "http://example.invalid")
    assert "rbi_kyc_rrb_2025: missing title or HTTPS source" in registry.validate_registry()
    monkeypatch.setitem(registry.INSTRUMENTS["rbi_kyc_rrb_2025"], "source_url", original)


def test_validator_rejects_duplicate_succession_relationship(monkeypatch):
    import ml.regulation_registry as registry

    original = registry.SUCCESSION_RELATIONSHIPS
    monkeypatch.setattr(registry, "SUCCESSION_RELATIONSHIPS", original + (original[0],))
    assert "duplicate succession relationship" in registry.validate_registry()


def test_validator_rejects_missing_publication_date(monkeypatch):
    import ml.regulation_registry as registry

    monkeypatch.setitem(registry.INSTRUMENTS["rbi_kyc_rrb_2025"], "publication_date", None)
    assert "rbi_kyc_rrb_2025: missing publication_date" in registry.validate_registry()


def test_validator_rejects_invalid_succession_type(monkeypatch):
    import ml.regulation_registry as registry

    original = registry.SUCCESSION_RELATIONSHIPS
    bad = dict(original[0], relationship_type="REPEALS_EVERYTHING")
    monkeypatch.setattr(registry, "SUCCESSION_RELATIONSHIPS", (bad,) + original[1:])
    assert "succession relationship has unsupported type" in registry.validate_registry()


def test_datetime_inputs_are_normalized_to_calendar_date():
    from datetime import datetime
    result = resolve_instruments(
        "fraud_risk_management", "commercial_bank",
        datetime(2026, 8, 1, 23, 59),
    )
    assert result["as_of"] == "2026-08-01"


def test_validator_rejects_entity_scope_overlap(monkeypatch):
    import ml.regulation_registry as registry
    monkeypatch.setitem(
        registry.INSTRUMENTS["rbi_kyc_rrb_2025"],
        "excluded_entities",
        ("regional_rural_bank",),
    )
    assert "rbi_kyc_rrb_2025: entity is both included and excluded" in registry.validate_registry()


def test_validator_rejects_unknown_excluded_entity(monkeypatch):
    import ml.regulation_registry as registry
    monkeypatch.setitem(
        registry.INSTRUMENTS["rbi_kyc_rrb_2025"],
        "excluded_entities",
        ("not_a_supported_entity",),
    )
    assert "rbi_kyc_rrb_2025: unknown entity not_a_supported_entity" in registry.validate_registry()


def test_validator_rejects_invalid_provision_evidence_url(monkeypatch):
    import ml.regulation_registry as registry
    provision = dict(registry.INSTRUMENTS["rbi_kyc_sop_rrb_2026"]["provision_effectivity"][0])
    provision["evidence_url"] = "http://example.invalid"
    monkeypatch.setitem(
        registry.INSTRUMENTS["rbi_kyc_sop_rrb_2026"],
        "provision_effectivity",
        (provision,),
    )
    assert "rbi_kyc_sop_rrb_2026: provision missing HTTPS evidence URL" in registry.validate_registry()


def test_validator_rejects_update_date_before_publication(monkeypatch):
    import ml.regulation_registry as registry
    monkeypatch.setitem(
        registry.INSTRUMENTS["rbi_kyc_rrb_2025"],
        "updated_as_of",
        "2025-11-27",
    )
    assert "rbi_kyc_rrb_2025: update date precedes publication" in registry.validate_registry()


def test_validator_rejects_duplicate_entity_scope_entry(monkeypatch):
    import ml.regulation_registry as registry
    monkeypatch.setitem(
        registry.INSTRUMENTS["rbi_kyc_rrb_2025"],
        "entity_scope",
        ("regional_rural_bank", "regional_rural_bank"),
    )
    assert "rbi_kyc_rrb_2025: duplicate entity scope entry" in registry.validate_registry()
