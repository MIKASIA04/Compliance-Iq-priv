"""Structural contract tests for the proposed regulatory answer rubric.

These tests do not assess legal correctness. They ensure the draft rubric covers
exactly the frozen KYC/PMLA/DPDP question IDs without mutating benchmark data.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[2]
GENERATOR = BACKEND / "data" / "eval" / "make_questions.py"
RUBRIC = BACKEND / "review" / "PROPOSED_REGULATORY_GOLD_ANSWER_RUBRIC_V1_2026-12-11.md"


def load_frozen_questions(tmp_path):
    output = tmp_path / "questions.json"
    subprocess.run(
        [sys.executable, str(GENERATOR), "--questions-only", "--output", str(output)],
        cwd=BACKEND,
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(output.read_text(encoding="utf-8"))


def test_proposed_rubric_covers_all_and_only_regulatory_question_ids(tmp_path):
    questions = load_frozen_questions(tmp_path)
    expected = {
        item["id"]
        for item in questions
        if item["family"] in {"kyc", "pmla", "dpdp"}
    }
    text = RUBRIC.read_text(encoding="utf-8")
    actual = re.findall(r"^\|\s*((?:K|P|D)\d{2})\s*\|", text, flags=re.MULTILINE)
    assert len(actual) == 51
    assert len(actual) == len(set(actual)), "rubric contains duplicate question IDs"
    assert set(actual) == expected
    assert len(expected) == 51


def test_rubric_explicitly_preserves_protected_benchmark_and_legal_review_boundary():
    text = RUBRIC.read_text(encoding="utf-8")
    assert "Not wired into the benchmark" in text
    assert "human legal" in text.lower()
    assert "No existing benchmark question" in text
