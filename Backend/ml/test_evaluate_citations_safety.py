"""Safety tests for the legacy live retrieval evaluator; no retrieval service is imported."""
import pytest
from ml import evaluate_citations

def test_live_evaluator_is_blocked_without_explicit_opt_in(monkeypatch):
    monkeypatch.delenv("COMPLIANCEIQ_ENABLE_LIVE_CITATION_EVAL", raising=False)
    monkeypatch.setattr(evaluate_citations, "run_evaluation",
                        lambda graph_mode: pytest.fail("live evaluation must not start"))
    with pytest.raises(SystemExit, match="Blocked: this legacy evaluator"):
        evaluate_citations.main()

def test_live_evaluator_has_explicit_question_count_and_legacy_scope():
    assert len(evaluate_citations.QUESTIONS) == 18
    assert all(item["expected_regulation_id"] == "rbi_kyc_2023"
               for item in evaluate_citations.QUESTIONS[:6])

def test_evaluation_errors_are_excluded_from_metric_denominator():
    rows = [
        {"exists": 1, "current": 1, "relevant": 1, "all_three": 1, "error": False},
        {"exists": 0, "current": 0, "relevant": 0, "all_three": 0, "error": True},
    ]
    assert evaluate_citations.percentage(rows, "all_three") == 100.0


def test_all_evaluation_errors_produce_zero_instead_of_division_error():
    rows = [
        {"exists": 0, "current": 0, "relevant": 0, "all_three": 0, "error": True},
    ]
    assert evaluate_citations.percentage(rows, "exists") == 0.0


def test_flat_mode_does_not_claim_graph_current_version_resolution():
    citation = {
        "original_regulation_id": "pmla_2002",
        "current_regulation_id": "pmla_2002",
        "status": "current",
    }
    assert evaluate_citations.evaluate_citation(citation, "pmla_2002", False) == (1, 0, 1, 0)


def test_graph_mode_requires_current_id_and_current_status():
    stale = {"original_regulation_id": "pmla_2002", "current_regulation_id": "pmla_2002", "status": "superseded"}
    current = {"original_regulation_id": "pmla_2002", "current_regulation_id": "pmla_2002", "status": "current"}
    assert evaluate_citations.evaluate_citation(stale, "pmla_2002", True) == (1, 0, 1, 0)
    assert evaluate_citations.evaluate_citation(current, "pmla_2002", True) == (1, 1, 1, 1)
