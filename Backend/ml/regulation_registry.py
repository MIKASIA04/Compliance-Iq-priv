"""Date-aware regulation registry used by ComplianceIQ retrieval.

Conservative metadata only: phased commencement and unsupported scope labels
resolve to unknown/not applicable rather than being guessed.
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass(frozen=True)
class Regulation:
    id: str
    name: str
    year: int
    family: str
    effective_from: Optional[date] = None
    repealed_on: Optional[date] = None
    scope: str = "all"
    phased: bool = False

REGULATIONS = [
    Regulation("rbi_kyc_2016","RBI Master Direction - KYC 2016",2016,"kyc",date(2016,2,25),scope="legacy-regulated-entities"),
    Regulation("rbi_kyc_2025","RBI (Commercial Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="commercial_banks"),
    Regulation("rbi_kyc_sfb_2025","RBI (Small Finance Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="small_finance_banks"),
    Regulation("rbi_kyc_payments_2025","RBI (Payments Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="payments_banks"),
    Regulation("rbi_kyc_lab_2025","RBI (Local Area Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="local_area_banks"),
    Regulation("rbi_kyc_rrb_2025","RBI (Regional Rural Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="regional_rural_banks"),
    Regulation("rbi_kyc_ucb_2025","RBI (Urban Co-operative Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="urban_cooperative_banks"),
    Regulation("rbi_kyc_rcb_2025","RBI (Rural Co-operative Banks - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="rural_cooperative_banks"),
    Regulation("rbi_kyc_nbfc_2025","RBI (NBFC - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="nbfcs"),
    Regulation("rbi_kyc_aifi_2025","RBI (All India Financial Institutions - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="aifis"),
    Regulation("rbi_kyc_arc_2025","RBI (Asset Reconstruction Companies - KYC) Directions 2025",2025,"kyc",date(2025,11,28),scope="arcs"),








    Regulation("pmla_2002","Prevention of Money Laundering Act 2002",2002,"pmla",date(2005,7,1)),
    Regulation("rbi_digital_lending_2022","RBI Digital Lending Guidelines 2022",2022,"lending",date(2022,9,2),date(2025,5,8),"regulated_entities"),
    Regulation("rbi_digital_lending_2025","RBI Digital Lending Directions 2025",2025,"lending",date(2025,5,8),scope="regulated_entities"),
    Regulation("rbi_fraud_2016","RBI Master Directions on Frauds 2016",2016,"fraud",date(2016,7,1),scope="banks_and_select_fis"),
    Regulation("rbi_fraud_2024","RBI Fraud Risk Management Directions 2024",2024,"fraud",date(2024,7,15),scope="banks_and_select_fis"),
    Regulation("rbi_fraud_2026","RBI (Commercial Banks - Fraud Risk Management) Directions 2026",2026,"fraud",date(2026,7,31),scope="commercial_banks"),
    Regulation("dpdp_2023","Digital Personal Data Protection Act 2023",2023,"dpdp",phased=True,scope="phased_commencement"),
    Regulation("dpdp_rules_2025","DPDP Rules 2025",2025,"dpdp",date(2025,11,13),scope="phased_commencement",phased=True),
]
REGISTRY_BY_ID = {r.id:r for r in REGULATIONS}
RELATIONSHIPS = [
    ("rbi_kyc_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_sfb_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_payments_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_lab_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_rrb_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_ucb_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_rcb_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_nbfc_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_aifi_2025","SUPERSEDES","rbi_kyc_2016"),
    ("rbi_kyc_arc_2025","SUPERSEDES","rbi_kyc_2016"),








    ("rbi_digital_lending_2025","SUPERSEDES","rbi_digital_lending_2022"),
    ("rbi_fraud_2024","SUPERSEDES","rbi_fraud_2016"),
    ("rbi_fraud_2026","SUPERSEDES","rbi_fraud_2024"),
]

@dataclass(frozen=True)
class StatusResult:
    status: str
    superseded_by: Optional[str] = None
    since: Optional[date] = None
    reason: str = ""

def _successors(reg_id):
    return [new for new, rel, old in RELATIONSHIPS if rel == "SUPERSEDES" and old == reg_id]

def _predecessors(reg_id):
    return [old for new, rel, old in RELATIONSHIPS if rel == "SUPERSEDES" and new == reg_id]

def _scope_applies(regulation_id, institution=None):
    """Apply broad-scope instruments without entity metadata; never guess a restricted scope."""
    scope = REGISTRY_BY_ID[regulation_id].scope
    if institution is None:
        return scope in {"all", "regulated_entities", "legacy-regulated-entities"}
    return institution_applies(regulation_id, institution)


def status_as_of(reg_id, as_of, institution=None):
    reg = REGISTRY_BY_ID[reg_id]
    if reg.phased:
        return StatusResult("unknown", reason="Phased commencement is not modelled at provision level.")
    if not _scope_applies(reg_id, institution):
        return StatusResult(
            "unknown",
            reason="Institution type is required to determine whether this regulation applies.",
        )
    if reg.effective_from and as_of < reg.effective_from:
        return StatusResult("not_yet_effective", since=reg.effective_from)
    successors = _successors(reg_id)
    if institution is None and any(
        REGISTRY_BY_ID[s].effective_from is not None
        and REGISTRY_BY_ID[s].effective_from <= as_of
        and REGISTRY_BY_ID[s].scope not in {"all", "regulated_entities", "legacy-regulated-entities"}
        for s in successors
    ):
        return StatusResult(
            "unknown",
            reason="Institution type is required to determine whether a restricted successor applies.",
        )
    if any(REGISTRY_BY_ID[s].effective_from is None for s in successors):
        return StatusResult("unknown", reason="A superseding instrument has no verified effective date.")
    active = [
        REGISTRY_BY_ID[s] for s in successors
        if REGISTRY_BY_ID[s].effective_from <= as_of
        and _scope_applies(s, institution)
    ]
    if active:
        latest = max(active, key=lambda x:x.effective_from)
        return StatusResult("superseded", latest.id, latest.effective_from)
    if reg.repealed_on and as_of >= reg.repealed_on and _scope_applies(reg_id, institution):
        return StatusResult("repealed", since=reg.repealed_on)
    return StatusResult("current", since=reg.effective_from)

_KNOWN_INSTITUTIONS = {
    "commercial_bank", "commercial_banks", "bank", "sbi", "new_bank",
    "sfb", "small_finance_bank", "payments_bank", "payment_bank",
    "lab", "local_area_bank", "rrb", "foreign_bank", "aifi",
    "nbfc", "housing_finance_company", "cooperative_bank", "arc", "asset_reconstruction_company",
    "urban_cooperative_bank", "rural_cooperative_bank",
}


def applicable_version(reg_id, as_of, institution=None):
    """Resolve the applicable edition for a date and, when known, institution.

    Supersession edges are not assumed to replace an instrument for entities
    outside the successor's stated scope. If retrieval starts from an
    out-of-scope successor, walk back to the nearest in-scope predecessor.
    """
    if reg_id not in REGISTRY_BY_ID:
        raise KeyError(reg_id)
    if institution is not None:
        entity = institution.strip().lower().replace(" ", "_")
        if entity not in _KNOWN_INSTITUTIONS:
            return None
    seen, current = set(), reg_id
    while current not in seen:
        seen.add(current)
        reg = REGISTRY_BY_ID[current]
        if reg.phased:
            return None
        if reg.effective_from and as_of < reg.effective_from:
            prior = _predecessors(current)
            if not prior:
                return current if institution is None or institution_applies(current, institution) else None
            current = prior[0]
            continue
        successors = _successors(current)
        if institution is None and any(
            REGISTRY_BY_ID[s].effective_from is not None
            and REGISTRY_BY_ID[s].effective_from <= as_of
            and REGISTRY_BY_ID[s].scope not in {"all", "regulated_entities", "legacy-regulated-entities"}
            for s in successors
        ):
            return None
        if not _scope_applies(current, institution):
            prior = _predecessors(current)
            if not prior:
                return None
            current = prior[0]
            continue
        active = [
            REGISTRY_BY_ID[s] for s in _successors(current)
            if REGISTRY_BY_ID[s].effective_from
            and REGISTRY_BY_ID[s].effective_from <= as_of
            and _scope_applies(s, institution)
        ]
        if not active:
            return current
        current = max(active, key=lambda x:x.effective_from).id
    raise ValueError(f"SUPERSEDES cycle through {current}")

def institution_applies(regulation_id, institution):
    scope = REGISTRY_BY_ID[regulation_id].scope
    entity = (institution or "").strip().lower().replace(" ", "_")
    if scope in {"all","regulated_entities","legacy-regulated-entities"}:
        return True
    if scope == "commercial_banks":
        return entity in {"commercial_bank","commercial_banks","bank","sbi","new_bank"}
    if scope == "small_finance_banks":
        return entity in {"sfb","small_finance_bank"}
    if scope == "payments_banks":
        return entity in {"payments_bank","payment_bank"}
    if scope == "local_area_banks":
        return entity in {"lab","local_area_bank"}
    if scope == "regional_rural_banks":
        return entity == "rrb"
    if scope == "urban_cooperative_banks":
        return entity == "urban_cooperative_bank"
    if scope == "rural_cooperative_banks":
        return entity in {"rural_cooperative_bank","state_cooperative_bank","central_cooperative_bank"}
    if scope == "nbfcs":
        return entity in {"nbfc","housing_finance_company"}
    if scope == "aifis":
        return entity == "aifi"
    if scope == "arcs":
        return entity in {"arc","asset_reconstruction_company"}
    if scope == "banks_and_select_fis":
        return entity in {"commercial_bank","commercial_banks","bank","sfb","small_finance_bank",
                          "payments_bank","payment_bank","lab","local_area_bank","rrb",
                          "foreign_bank","aifi","sbi","new_bank"}
    return False
