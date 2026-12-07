"""Date-aware regulation registry used by ComplianceIQ retrieval.

Dates/scopes are taken from the project's reviewed 7 Dec 2026 registry notes.
This registry deliberately returns unknown when a successor has no verified
commencement date. It is a metadata layer; it does not replace official legal review.
"""
from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass(frozen=True)
class Regulation:
    id: str
    name: str
    family: str
    effective_from: Optional[date] = None
    repealed_on: Optional[date] = None
    scope: str = "all"
    phased: bool = False
    date_verified: bool = False

REGULATIONS = [
    Regulation("rbi_kyc_2016", "RBI Master Direction - KYC 2016", "kyc",
               date(2016,2,25), date(2025,11,28), "legacy-regulated-entities", date_verified=True),
    Regulation("rbi_kyc_2025", "RBI (Commercial Banks - KYC) Directions 2025", "kyc",
               date(2025,11,28), scope="commercial_banks", date_verified=True),
    Regulation("pmla_2002", "Prevention of Money Laundering Act 2002", "pmla",
               date(2005,7,1), scope="all", date_verified=True),
    Regulation("rbi_digital_lending_2022", "RBI Digital Lending Guidelines 2022", "lending",
               date(2022,9,2), date(2025,5,8), scope="regulated_entities", date_verified=True),
    Regulation("rbi_digital_lending_2025", "RBI Digital Lending Directions 2025", "lending",
               date(2025,5,8), scope="regulated_entities", date_verified=True),
    Regulation("rbi_fraud_2016", "RBI Master Directions on Frauds 2016", "fraud",
               date(2016,7,1), scope="legacy-banking-entities", date_verified=True),
    Regulation("rbi_fraud_2024", "RBI Fraud Risk Management Directions 2024", "fraud",
               date(2024,7,15), scope="banks_and_select_fis", date_verified=True),
    Regulation("rbi_fraud_2026", "RBI (Commercial Banks - Fraud Risk Management) Directions 2026", "fraud",
               date(2026,7,31), scope="commercial_banks", date_verified=True),
    Regulation("dpdp_2023", "Digital Personal Data Protection Act 2023", "dpdp",
               scope="phased_commencement", phased=True),
    Regulation("dpdp_rules_2025", "DPDP Rules 2025", "dpdp",
               date(2025,11,13), scope="phased_commencement", phased=True, date_verified=True),
]
REGISTRY_BY_ID = {r.id:r for r in REGULATIONS}
RELATIONSHIPS = [
    ("rbi_kyc_2025","SUPERSEDES","rbi_kyc_2016"),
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

def status_as_of(reg_id, as_of):
    reg = REGISTRY_BY_ID[reg_id]
    if reg.phased:
        return StatusResult("unknown", reason="Phased commencement is not modelled at provision level.")
    if reg.effective_from and as_of < reg.effective_from:
        return StatusResult("not_yet_effective", since=reg.effective_from)
    successors = [_ for _ in _successors(reg_id)]
    undated = [sid for sid in successors if REGISTRY_BY_ID[sid].effective_from is None]
    if undated:
        return StatusResult("unknown", reason=f"Successor commencement date missing: {undated}")
    active = [REGISTRY_BY_ID[sid] for sid in successors
              if REGISTRY_BY_ID[sid].effective_from and REGISTRY_BY_ID[sid].effective_from <= as_of]
    if active:
        latest = max(active, key=lambda x:x.effective_from)
        return StatusResult("superseded", latest.id, latest.effective_from)
    if reg.repealed_on and as_of >= reg.repealed_on:
        return StatusResult("repealed", since=reg.repealed_on)
    return StatusResult("current", since=reg.effective_from)

def applicable_version(reg_id, as_of):
    seen, current = set(), reg_id
    while current not in seen:
        seen.add(current)
        reg = REGISTRY_BY_ID[current]
        if reg.phased:
            return None
        if reg.effective_from and as_of < reg.effective_from:
            prior = _predecessors(current)
            if not prior:
                return current
            current = prior[0]
            continue
        next_versions = [REGISTRY_BY_ID[s] for s in _successors(current)
                         if REGISTRY_BY_ID[s].effective_from and REGISTRY_BY_ID[s].effective_from <= as_of]
        if not next_versions:
            return current
        current = max(next_versions, key=lambda x:x.effective_from).id
    raise ValueError(f"SUPERSEDES cycle through {current}")

def institution_applies(regulation_id, institution):
    """Conservative applicability gate; unknown entity labels fail closed."""
    scope = REGISTRY_BY_ID[regulation_id].scope
    entity = (institution or "").strip().lower().replace(" ", "_")
    if scope in {"all", "regulated_entities", "legacy-regulated-entities"}:
        return True
    if scope == "commercial_banks":
        return entity in {"commercial_bank", "commercial_banks", "bank", "sbi", "new_bank"}
    if scope == "banks_and_select_fis":
        return entity in {"commercial_bank","commercial_banks","bank","sfb","small_finance_bank",
                          "payments_bank","payment_bank","lab","local_area_bank","rrb",
                          "foreign_bank","aifi","sbi","new_bank"}
    if scope in {"legacy-banking-entities","phased_commencement"}:
        return False
    return False
