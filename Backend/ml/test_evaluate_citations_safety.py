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