"""Offline, entity-scoped regulatory metadata resolver. No graph or vector-store I/O."""
from copy import deepcopy
from datetime import date, datetime

ENTITY_TYPES = frozenset({
    "commercial_bank", "small_finance_bank", "payments_bank",
    "local_area_bank", "regional_rural_bank",
    "all_india_financial_institution", "urban_cooperative_bank",
    "rural_cooperative_bank", "non_bank_financial_company",
})

INSTRUMENTS = {
    "rbi_fraud_2024": {
        "document_id": "rbi_fraud_2024", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2024",
        "instrument_type": "direction", "entity_scope": ("commercial_bank", "regional_rural_bank", "all_india_financial_institution"),
        "excluded_entities": (), "publication_date": "2024-07-15", "effective_from": "2024-07-15",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx?id=12702",
        "reference_number": None, "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "source_audited; paragraph_and_hash_pending",
    },
    "rbi_fraud_commercial_banks_2026": {
        "document_id": "rbi_fraud_commercial_banks_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Commercial Banks",
        "instrument_type": "direction", "entity_scope": ("commercial_bank",),
        "excluded_entities": ("small_finance_bank", "payments_bank", "local_area_bank", "regional_rural_bank", "all_india_financial_institution"),
        "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13641",
        "reference_number": None, "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "source_audited; paragraph_and_hash_pending",
    },
    "rbi_fraud_rrb_2026": {
        "document_id": "rbi_fraud_rrb_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — RRBs",
        "instrument_type": "direction", "entity_scope": ("regional_rural_bank",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13599",
        "reference_number": None, "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "source_audited; paragraph_and_hash_pending",
    },
    "rbi_fraud_aifi_2026": {
        "document_id": "rbi_fraud_aifi_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — AIFIs",
        "instrument_type": "direction", "entity_scope": ("all_india_financial_institution",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13596",
        "reference_number": None, "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "source_audited; paragraph_and_hash_pending",
    },
    "rbi_fraud_sfb_2026": {
        "document_id": "rbi_fraud_sfb_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Small Finance Banks",
        "instrument_type": "direction", "entity_scope": ("small_finance_bank",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13632",
        "reference_number": "RBI/DoS/2026-27/421", "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "official_source_checked; paragraph_hash_and_legacy_predecessor_mapping_pending",
    },
    "rbi_fraud_payments_banks_2026": {
        "document_id": "rbi_fraud_payments_banks_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Payments Banks",
        "instrument_type": "direction", "entity_scope": ("payments_bank",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13623",
        "reference_number": "RBI/DoS/2026-27/430", "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "official_source_checked; paragraph_hash_and_legacy_predecessor_mapping_pending",
    },
    "rbi_fraud_lab_2026": {
        "document_id": "rbi_fraud_lab_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Local Area Banks",
        "instrument_type": "direction", "entity_scope": ("local_area_bank",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13607",
        "reference_number": "RBI/DoS/2026-27/446", "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "official_source_checked; paragraph_hash_and_legacy_predecessor_mapping_pending",
    },
    "rbi_fraud_ucb_2026": {
        "document_id": "rbi_fraud_ucb_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Urban Co-operative Banks",
        "instrument_type": "direction", "entity_scope": ("urban_cooperative_bank",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13614",
        "reference_number": "RBI/DoS/2026-27/439", "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "official_source_checked; paragraph_hash_and_legacy_predecessor_mapping_pending",
    },
    "rbi_fraud_rcb_2026": {
        "document_id": "rbi_fraud_rcb_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Rural Co-operative Banks",
        "instrument_type": "direction", "entity_scope": ("rural_cooperative_bank",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13602",
        "reference_number": "RBI/DoS/2026-27/451", "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "official_source_checked; paragraph_hash_and_legacy_predecessor_mapping_pending",
    },
    "rbi_fraud_nbfc_2026": {
        "document_id": "rbi_fraud_nbfc_2026", "family": "fraud_risk_management",
        "official_title": "RBI Fraud Risk Management Directions 2026 — Applicable NBFCs",
        "instrument_type": "direction", "entity_scope": ("non_bank_financial_company",),
        "excluded_entities": (), "publication_date": "2026-07-31", "effective_from": "2026-07-31",
        "updated_as_of": None, "provision_effectivity": (),
        "source_url": "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13590",
        "reference_number": "RBI/DoS/2026-27/463", "source_file_sha256": None, "retrieved_at": None,
        "applicability_note": "Applicable NBFCs: Upper Layer, Middle Layer, and Base Layer with asset size ₹500 crore and above; preserve RBI's defined scope.",
        "provenance_status": "official_source_checked; paragraph_hash_and_legacy_predecessor_mapping_pending",
    },
}

_KYC = (
    ("rbi_kyc_commercial_banks_2025", "commercial_bank", "Commercial Banks", "13141", "RBI/DOR/2025-26/169", "2026-11-27", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141"),
    ("rbi_kyc_sfb_2025", "small_finance_bank", "Small Finance Banks", "13109", "RBI/DOR/2025-26/200", "2026-11-27", "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13109"),
    ("rbi_kyc_payments_banks_2025", "payments_bank", "Payments Banks", "13090", "RBI/DOR/2025-26/218", "2026-11-27", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13090"),
    ("rbi_kyc_lab_2025", "local_area_bank", "Local Area Banks", "13064", "RBI/DOR/2025-26/243", "2026-11-27", "https://rbi.org.in/ScriptS/BS_ViewMasDirections.aspx?id=13064"),
    ("rbi_kyc_rrb_2025", "regional_rural_bank", "Regional Rural Banks", "13040", "RBI/DOR/2025-26/266", "2026-11-27", "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13040"),
    ("rbi_kyc_aifi_2025", "all_india_financial_institution", "All India Financial Institutions", "12969", "RBI/DOR/2025-26/335", "2025-12-29", "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12969"),
    ("rbi_kyc_ucb_2025", "urban_cooperative_bank", "Urban Co-operative Banks", "13014", "RBI/DOR/2025-26/291", "2026-11-27", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13014"),
    ("rbi_kyc_rcb_2025", "rural_cooperative_bank", "Rural Co-operative Banks", "12988", "RBI/DOR/2025-26/316", "2026-09-18", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12988"),
    ("rbi_kyc_nbfc_2025", "non_bank_financial_company", "Non-Banking Financial Companies", "12943", "RBI/DOR/2025-26/361", "2025-12-29", "https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=12943"),
)
for doc_id, entity, label, source_id, reference_number, updated_as_of, source_url in _KYC:
    INSTRUMENTS[doc_id] = {
        "document_id": doc_id, "family": "kyc",
        "official_title": f"RBI Know Your Customer Directions 2025 — {label}",
        "instrument_type": "master_direction", "entity_scope": (entity,), "excluded_entities": (),
        "publication_date": "2025-11-28", "effective_from": None,
        "updated_as_of": updated_as_of, "provision_effectivity": (),
        "source_url": source_url,
        "reference_number": reference_number, "source_file_sha256": None, "retrieved_at": None,
        "provenance_status": "source_audited; commencement_not_inferred_from_update_date",
    }

# Institution-specific RBI amendments. Default SOP commencement is 1 July 2027;
# earlier adoption is represented only when a verified bank date is supplied.
_SOP = (
    ("rbi_kyc_sop_cb_2026", "commercial_bank", "13763"),
    ("rbi_kyc_sop_sfb_2026", "small_finance_bank", "13764"),
    ("rbi_kyc_sop_pb_2026", "payments_bank", "13768"),
    ("rbi_kyc_sop_lab_2026", "local_area_bank", "13765"),
    ("rbi_kyc_sop_rrb_2026", "regional_rural_bank", "13766"),
    ("rbi_kyc_sop_ucb_2026", "urban_cooperative_bank", "13767"),
)
for doc_id, entity, notification_id in _SOP:
    url = f"https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id={notification_id}&Mode=0"
    INSTRUMENTS[doc_id] = {
        "document_id": doc_id, "family": "money_mule_debit_hold_sop",
        "official_title": "RBI KYC Directions amendment — Money Mule Debit-Hold SOP 2026",
        "instrument_type": "amendment", "entity_scope": (entity,), "excluded_entities": (),
        "publication_date": "2026-11-27", "effective_from": None, "updated_as_of": None,
        "provision_effectivity": ({
            "provision": "money_mule_debit_hold_sop",
            "default_effective_from": "2027-07-01",
            "earlier_bank_adoption_permitted": True,
            "evidence_url": url,
        },),
        "source_url": url, "reference_number": None, "source_file_sha256": None,
        "retrieved_at": None, "provenance_status": "source_audited; paragraph_and_hash_pending",
    }

SUCCESSION_RELATIONSHIPS = (
    {"successor_document_id": "rbi_fraud_commercial_banks_2026", "predecessor_document_id": "rbi_fraud_2024",
     "relationship_type": "SUPERSEDES", "entity_scope": ("commercial_bank",), "effective_from": "2026-07-31"},
    {"successor_document_id": "rbi_fraud_rrb_2026", "predecessor_document_id": "rbi_fraud_2024",
     "relationship_type": "SUPERSEDES", "entity_scope": ("regional_rural_bank",), "effective_from": "2026-07-31"},
    {"successor_document_id": "rbi_fraud_aifi_2026", "predecessor_document_id": "rbi_fraud_2024",
     "relationship_type": "SUPERSEDES", "entity_scope": ("all_india_financial_institution",), "effective_from": "2026-07-31"},
)


def _date(value):
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if not isinstance(value, str):
        raise TypeError("date must be datetime.date or ISO YYYY-MM-DD")
    return date.fromisoformat(value)


def get_instrument(document_id):
    """Return a defensive copy of a registry record."""
    record = INSTRUMENTS.get(document_id)
    return deepcopy(record) if record else None


def provision_effective_on(document_id, institution_type, *, bank_adoption_date=None):
    """Resolve SOP commencement; caller must supply only a verified early-adoption date."""
    record = INSTRUMENTS.get(document_id)
    if not record or institution_type not in ENTITY_TYPES or institution_type not in record["entity_scope"]:
        return None
    for provision in record["provision_effectivity"]:
        if provision["provision"] == "money_mule_debit_hold_sop":
            default = _date(provision["default_effective_from"])
            if bank_adoption_date is None:
                return default
            adopted = _date(bank_adoption_date)
            publication = _date(record["publication_date"])
            if adopted < publication:
                raise ValueError("bank adoption date cannot precede publication of the amendment")
            if adopted > default:
                raise ValueError("bank adoption date cannot be later than default commencement")
            return adopted
    return None


def resolve_instruments(family, institution_type, as_of, *, bank_adoption_date=None):
    """Resolve applicable instruments; unknown scope/date is never guessed."""
    as_of = _date(as_of)
    if institution_type not in ENTITY_TYPES:
        return {"family": family, "institution_type": institution_type, "as_of": as_of.isoformat(),
                "records": [], "current_document_ids": [], "review_required": True,
                "review_reasons": ["unknown_or_unsupported_institution_type"]}

    records = []
    for source in INSTRUMENTS.values():
        if source["family"] != family or institution_type not in source["entity_scope"]:
            continue
        if _date(source["publication_date"]) > as_of:
            continue
        record = deepcopy(source)
        if family == "money_mule_debit_hold_sop":
            effective = provision_effective_on(source["document_id"], institution_type,
                                                bank_adoption_date=bank_adoption_date)
            record["resolved_effective_from"] = effective.isoformat()
            record["resolution_status"] = "effective" if effective <= as_of else "not_yet_effective"
        elif source["effective_from"] is None:
            record["resolved_effective_from"] = None
            record["resolution_status"] = "effective_date_unverified"
        else:
            effective = _date(source["effective_from"])
            record["resolved_effective_from"] = effective.isoformat()
            record["resolution_status"] = "effective" if effective <= as_of else "not_yet_effective"
        records.append(record)

    for rel in SUCCESSION_RELATIONSHIPS:
        if institution_type not in rel["entity_scope"] or _date(rel["effective_from"]) > as_of:
            continue
        successor = next((r for r in records if r["document_id"] == rel["successor_document_id"]), None)
        predecessor = next((r for r in records if r["document_id"] == rel["predecessor_document_id"]), None)
        if successor and predecessor and successor["resolution_status"] == "effective":
            predecessor["resolution_status"] = "superseded"
            predecessor["superseded_by"] = successor["document_id"]

    reasons = []
    if any(r["resolution_status"] == "effective_date_unverified" for r in records):
        reasons.append("one_or_more_instruments_have_unverified_commencement_dates")
    if not records:
        reasons.append("no_source_audited_instrument_for_entity_and_family")
    if any(r["resolution_status"] == "not_yet_effective" for r in records):
        reasons.append("one_or_more_instruments_are_not_yet_effective")
    # A date/scope match is not a source-authenticated legal resolution. Keep
    # candidates visible, but require review until the exact source artifact
    # and retrieval timestamp are bound to each record.
    if any(not r.get("source_file_sha256") or not r.get("retrieved_at")
           or "pending" in str(r.get("provenance_status", "")).lower()
           for r in records):
        reasons.append("source_artifact_hash_or_retrieval_provenance_pending")
    records.sort(key=lambda r: (r["publication_date"], r["document_id"]))
    return {"family": family, "institution_type": institution_type, "as_of": as_of.isoformat(),
            "records": records,
            "current_document_ids": [r["document_id"] for r in records if r["resolution_status"] == "effective"],
            "review_required": bool(reasons), "review_reasons": reasons}


def validate_registry():
    """Return structural errors; empty list means all static schema checks pass."""
    errors = []
    for key, record in INSTRUMENTS.items():
        if key != record.get("document_id"):
            errors.append(f"{key}: key/document_id mismatch")
        if not record.get("official_title") or not record.get("source_url", "").startswith("https://"):
            errors.append(f"{key}: missing title or HTTPS source")
        raw_scope = tuple(record.get("entity_scope", ()))
        raw_excluded = tuple(record.get("excluded_entities", ()))
        scope = set(raw_scope)
        excluded = set(raw_excluded)
        if len(raw_scope) != len(scope):
            errors.append(f"{key}: duplicate entity scope entry")
        if len(raw_excluded) != len(excluded):
            errors.append(f"{key}: duplicate excluded entity entry")
        if not scope:
            errors.append(f"{key}: empty entity scope")
        if scope & excluded:
            errors.append(f"{key}: entity is both included and excluded")
        for entity in scope | excluded:
            if entity not in ENTITY_TYPES:
                errors.append(f"{key}: unknown entity {entity}")
        parsed_dates = {}
        if record.get("publication_date") is None:
            errors.append(f"{key}: missing publication_date")
        for field in ("publication_date", "effective_from", "updated_as_of"):
            if record.get(field) is not None:
                try:
                    parsed_dates[field] = _date(record[field])
                except (TypeError, ValueError):
                    errors.append(f"{key}: invalid {field}")
        if (parsed_dates.get("effective_from") and parsed_dates.get("publication_date")
                and parsed_dates["effective_from"] < parsed_dates["publication_date"]):
            errors.append(f"{key}: commencement precedes publication")
        if (parsed_dates.get("updated_as_of") and parsed_dates.get("publication_date")
                and parsed_dates["updated_as_of"] < parsed_dates["publication_date"]):
            errors.append(f"{key}: update date precedes publication")
        for provision in record.get("provision_effectivity", ()):
            try:
                default_date = _date(provision["default_effective_from"])
                publication = parsed_dates.get("publication_date")
                if publication and default_date < publication:
                    errors.append(f"{key}: provision commencement precedes publication")
                if not provision.get("provision"):
                    errors.append(f"{key}: provision missing identifier")
                if not provision.get("evidence_url", "").startswith("https://"):
                    errors.append(f"{key}: provision missing HTTPS evidence URL")
                if not isinstance(provision.get("earlier_bank_adoption_permitted"), bool):
                    errors.append(f"{key}: invalid early-adoption flag")
            except (KeyError, TypeError, ValueError):
                errors.append(f"{key}: invalid provision commencement")

    seen_relationships = set()
    for rel in SUCCESSION_RELATIONSHIPS:
        identity = (rel.get("successor_document_id"), rel.get("predecessor_document_id"),
                    rel.get("relationship_type"), tuple(rel.get("entity_scope", ())))
        if identity in seen_relationships:
            errors.append("duplicate succession relationship")
        seen_relationships.add(identity)
        successor = INSTRUMENTS.get(rel.get("successor_document_id"))
        predecessor = INSTRUMENTS.get(rel.get("predecessor_document_id"))
        if not successor or not predecessor:
            errors.append("succession relationship references unknown document")
            continue
        raw_rel_scope = tuple(rel.get("entity_scope", ()))
        rel_scope = set(raw_rel_scope)
        if len(raw_rel_scope) != len(rel_scope):
            errors.append("succession relationship has duplicate entity scope")
        if not rel_scope:
            errors.append("succession relationship has empty entity scope")
        if not rel_scope.issubset(ENTITY_TYPES):
            errors.append("succession relationship has unknown entity scope")
        if rel.get("relationship_type") not in {"SUPERSEDES", "VERSION_OF", "REFERENCES"}:
            errors.append("succession relationship has unsupported type")
        if not rel_scope.issubset(set(successor["entity_scope"]) & set(predecessor["entity_scope"])):
            errors.append("succession relationship exceeds predecessor/successor scope")
        if successor["family"] != predecessor["family"]:
            errors.append("succession relationship crosses instrument families")
        try:
            effective = _date(rel["effective_from"])
            if effective < _date(successor["publication_date"]) or effective < _date(predecessor["publication_date"]):
                errors.append("succession date precedes an instrument publication")
        except (KeyError, TypeError, ValueError):
            errors.append("succession relationship has invalid date")
    return errors
