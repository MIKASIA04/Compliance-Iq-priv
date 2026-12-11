"""Tests for the offline KYC entity-applicability matrix validator."""
import copy
import json
import subprocess
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
MATRIX = BACKEND / "data" / "eval" / "kyc_entity_applicability_matrix.json"
VALIDATOR = BACKEND / "data" / "eval" / "validate_kyc_applicability_matrix.py"
sys.path.insert(0, str(VALIDATOR.parent))
from validate_kyc_applicability_matrix import PENDING, validate_matrix


def load_matrix():
    return json.loads(MATRIX.read_text(encoding="utf-8"))


def test_checked_in_matrix_is_structurally_valid_and_unscored():
    payload = load_matrix()
    assert validate_matrix(payload) == []
    assert payload["scored_pairs"] == 0
    assert all(row["evaluation_status"] == PENDING for row in payload["rows"])


def test_duplicate_pair_is_rejected():
    payload = load_matrix()
    payload["rows"].append(copy.deepcopy(payload["rows"][0]))
    assert any("duplicate question/entity pair" in error for error in validate_matrix(payload))


def test_wrong_entity_document_mapping_is_rejected():
    payload = load_matrix()
    payload["rows"][0]["expected_current_document_id"] = "rbi_kyc_sfb_2025"
    assert any("candidate document mismatch" in error for error in validate_matrix(payload))


def test_scored_pair_requires_source_locator_and_human_approval():
    payload = load_matrix()
    payload["rows"][0]["evaluation_status"] = "scored"
    payload["rows"][0]["source_paragraph_verified"] = True
    payload["rows"][0]["legal_semantic_review"] = "approved"
    payload["scored_pairs"] = 1
    errors = validate_matrix(payload)
    assert not any("scored_pairs" in error for error in errors)
    assert any("source_paragraph locator" in error for error in errors)


def test_cli_reports_structure_without_claiming_legal_validation():
    result = subprocess.run(
        [sys.executable, str(VALIDATOR), "--matrix", str(MATRIX)],
        cwd=BACKEND, check=True, capture_output=True, text=True,
    )
    assert '"candidate_pairs": 180' in result.stdout
    assert '"scored_pairs": 0' in result.stdout
    assert '"legal_applicability_determined": false' in result.stdout
