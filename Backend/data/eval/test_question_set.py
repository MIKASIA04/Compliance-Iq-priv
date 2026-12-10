"""Offline structural contract tests for the retrieval question set.

These tests generate the JSON without opening data/chunks.json or contacting
Neo4j, ChromaDB, Groq, or any other retrieval service.
"""
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path


BACKEND = Path(__file__).resolve().parents[2]
GENERATOR = Path(__file__).with_name("make_questions.py")


def load_questions(tmp_path):
    output = tmp_path / "questions.json"
    subprocess.run(
        [
            sys.executable,
            str(GENERATOR),
            "--questions-only",
            "--output",
            str(output),
        ],
        cwd=BACKEND,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(output.read_text(encoding="utf-8"))


def test_question_set_total_and_category_counts(tmp_path):
    questions = load_questions(tmp_path)
    counts = Counter(item["family"] for item in questions)
    assert len(questions) == 63
    assert counts == {
        "kyc": 20,
        "pmla": 15,
        "dpdp": 16,
        "fraud": 6,
        "none": 6,
    }
    assert sum(counts[family] for family in ("kyc", "pmla", "dpdp", "fraud")) == 57


def test_question_ids_are_unique_and_schema_is_complete(tmp_path):
    questions = load_questions(tmp_path)
    ids = [item["id"] for item in questions]
    assert len(ids) == len(set(ids))
    required = {
        "id", "family", "type", "question", "expected_current_id",
        "anchors", "anchors_superseded", "anchors_current", "enabled",
    }
    assert all(required <= item.keys() for item in questions)
    assert all(item["question"].strip() for item in questions)


def test_temporal_and_direct_questions_have_expected_source_and_anchors(tmp_path):
    questions = load_questions(tmp_path)
    for item in questions:
        if item["family"] == "kyc":
            assert item["expected_current_id"] == "rbi_kyc_2025"
            assert item["anchors_superseded"]
            assert item["anchors_current"]
        elif item["family"] in {"pmla", "dpdp"}:
            assert item["expected_current_id"] in {"pmla_2002", "dpdp_2023"}
            assert item["anchors"]
        elif item["family"] == "fraud":
            assert item["expected_current_id"] == "rbi_fraud_2026"
            assert item["anchors_current"]
            assert item["enabled"] is False


def test_out_of_corpus_questions_are_explicit_and_enabled(tmp_path):
    questions = load_questions(tmp_path)
    out_of_corpus = [item for item in questions if item["family"] == "none"]
    assert len(out_of_corpus) == 6
    assert all(item["type"] == "out_of_corpus" for item in out_of_corpus)
    assert all(item["expected_current_id"] is None for item in out_of_corpus)
    assert all(item["enabled"] is True for item in out_of_corpus)


def test_kyc_entity_matrix_is_explicit_and_unscored():
    matrix_path = BACKEND / "data" / "eval" / "kyc_entity_applicability_matrix.json"
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    assert matrix["baseline_unique_question_count"] == 20
    assert matrix["candidate_entity_count"] == 9
    assert matrix["candidate_entity_question_pairs"] == 180
    assert matrix["scored_pairs"] == 0
    assert len(matrix["rows"]) == 180
    assert len({row["entity_type"] for row in matrix["rows"]}) == 9
    assert len({row["question_id"] for row in matrix["rows"]}) == 20
    assert all(
        row["evaluation_status"] == "not_scored_pending_entity_source_paragraph_validation"
        and row["source_paragraph_verified"] is False
        and row["legal_semantic_review"] == "pending"
        for row in matrix["rows"]
    )



def test_kyc_scope_and_periodicity_questions_are_narrowly_worded(tmp_path):
    questions = {item["id"]: item for item in load_questions(tmp_path)}
    assert "Commercial Bank" in questions["K08"]["question"]
    assert "regulated entity" not in questions["K08"]["question"].lower()
    assert "Commercial Bank" in questions["K15"]["question"]
    assert "CNO order" in questions["K15"]["question"]
    assert "Commercial Bank" in questions["K20"]["question"]
    assert "Which account holders" not in questions["K20"]["question"]
    assert "10 years for low-risk customers" in questions["K09"]["anchors_current"][0]
    assert "eight years" not in questions["K09"]["anchors_current"][0].lower()
    assert "two years for high-risk customers" in questions["K20"]["anchors_current"][0]
    assert "eight years" not in questions["K20"]["anchors_current"][0].lower()
