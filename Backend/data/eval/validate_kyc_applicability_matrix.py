"""Structural validator for the candidate 180-pair KYC applicability matrix.

This tool does not determine legal applicability or score answers. It only checks
that a human-reviewed matrix is internally consistent and fails closed otherwise.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

EXPECTED_ENTITIES = {
    "commercial_bank": "rbi_kyc_commercial_banks_2025",
    "small_finance_bank": "rbi_kyc_sfb_2025",
    "payments_bank": "rbi_kyc_payments_banks_2025",
    "local_area_bank": "rbi_kyc_lab_2025",
    "regional_rural_bank": "rbi_kyc_rrb_2025",
    "all_india_financial_institution": "rbi_kyc_aifi_2025",
    "urban_cooperative_bank": "rbi_kyc_ucb_2025",
    "rural_cooperative_bank": "rbi_kyc_rcb_2025",
    "non_bank_financial_company": "rbi_kyc_nbfc_2025",
}
PENDING = "not_scored_pending_entity_source_paragraph_validation"


def validate_matrix(payload: dict) -> list[str]:
    errors = []
    rows = payload.get("rows")
    if not isinstance(rows, list):
        return ["rows must be a list"]

    if payload.get("schema_version") != "1.0":
        errors.append("unsupported schema_version")
    if payload.get("baseline_unique_question_count") != 20:
        errors.append("baseline_unique_question_count must remain 20")
    if payload.get("candidate_entity_count") != len(EXPECTED_ENTITIES):
        errors.append("candidate_entity_count does not match supported entity taxonomy")
    if payload.get("candidate_entity_question_pairs") != 180:
        errors.append("candidate_entity_question_pairs must remain 180")
    if len(rows) != 180:
        errors.append(f"expected 180 candidate rows; found {len(rows)}")

    seen = set()
    question_ids = set()
    entity_types = set()
    status_counts = Counter()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"row {index}: must be an object")
            continue
        qid, entity = row.get("question_id"), row.get("entity_type")
        key = (qid, entity)
        if key in seen:
            errors.append(f"row {index}: duplicate question/entity pair {key}")
        seen.add(key)
        if not isinstance(qid, str) or qid not in {f"K{i:02d}" for i in range(1, 21)}:
            errors.append(f"row {index}: invalid question_id")
        else:
            question_ids.add(qid)
        if entity not in EXPECTED_ENTITIES:
            errors.append(f"row {index}: unsupported entity_type {entity!r}")
        else:
            entity_types.add(entity)
            expected_doc = EXPECTED_ENTITIES[entity]
            if row.get("expected_current_document_id") != expected_doc:
                errors.append(f"row {index}: candidate document mismatch for {entity}")
        status = row.get("evaluation_status")
        status_counts[status] += 1
        if status == PENDING:
            if row.get("source_paragraph_verified") is not False:
                errors.append(f"row {index}: pending row cannot claim verified paragraph")
            if row.get("legal_semantic_review") != "pending":
                errors.append(f"row {index}: pending row must retain pending legal review")
        elif status == "scored":
            if row.get("source_paragraph_verified") is not True:
                errors.append(f"row {index}: scored row requires verified source paragraph")
            if row.get("legal_semantic_review") != "approved":
                errors.append(f"row {index}: scored row requires approved legal/semantic review")
            if not row.get("source_paragraph"):
                errors.append(f"row {index}: scored row requires source_paragraph locator")
        else:
            errors.append(f"row {index}: unsupported evaluation_status {status!r}")

    if len(question_ids) != 20:
        errors.append(f"expected 20 unique question IDs; found {len(question_ids)}")
    if entity_types != set(EXPECTED_ENTITIES):
        errors.append("matrix does not cover exactly the nine supported entity types")
    if payload.get("scored_pairs") != status_counts.get("scored", 0):
        errors.append("scored_pairs does not match rows marked scored")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--matrix",
        default="data/eval/kyc_entity_applicability_matrix.json",
        help="Path to the candidate matrix JSON",
    )
    args = parser.parse_args()
    payload = json.loads(Path(args.matrix).read_text(encoding="utf-8"))
    errors = validate_matrix(payload)
    if errors:
        print(json.dumps({"status": "INVALID", "errors": errors}, indent=2))
        return 1
    counts = Counter(row["evaluation_status"] for row in payload["rows"])
    print(json.dumps({
        "status": "STRUCTURALLY_VALID_NOT_LEGAL_VALIDATION",
        "candidate_pairs": len(payload["rows"]),
        "scored_pairs": counts.get("scored", 0),
        "pending_pairs": counts.get(PENDING, 0),
        "legal_applicability_determined": False,
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
