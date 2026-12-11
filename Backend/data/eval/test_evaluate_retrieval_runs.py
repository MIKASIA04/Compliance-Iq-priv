import pytest

from data.eval.evaluate_retrieval_runs import evaluate


def fixtures():
    gold = [{
        "question_id": "Q01",
        "expected_document_id": "rbi_kyc_commercial_banks_2025",
        "expected_entity": "commercial_bank",
        "as_of_date": "2026-12-11",
        "relevant_passage_ids": ["p1", "p2"],
    }]
    runs = [
        {
            "question_id": "Q01", "mode": "flat_rag",
            "corpus_snapshot_id": "snapshot-abc",
            "retrieved_passages": [
                {"passage_id": "p1", "document_id": "rbi_kyc_commercial_banks_2025", "entity": "commercial_bank", "effective_from": "2025-11-28"},
                {"passage_id": "wrong", "document_id": "rbi_kyc_2016", "entity": "commercial_bank", "effective_from": "2016-01-01"},
            ],
        },
        {
            "question_id": "Q01", "mode": "graph_rag",
            "corpus_snapshot_id": "snapshot-abc",
            "retrieved_passages": [
                {"passage_id": "p2", "document_id": "rbi_kyc_commercial_banks_2025", "entity": "commercial_bank", "effective_from": "2025-11-28"},
                {"passage_id": "p1", "document_id": "rbi_kyc_commercial_banks_2025", "entity": "commercial_bank", "effective_from": "2025-11-28"},
            ],
        },
    ]
    return gold, runs


def test_computes_metrics_from_paired_raw_runs():
    gold, runs = fixtures()
    result = evaluate(gold, runs, k=2)
    assert result["paired_flat_graph"] is True
    assert result["aggregates"]["flat_rag"]["mean_recall_at_k"] == 0.5
    assert result["aggregates"]["graph_rag"]["mean_recall_at_k"] == 1.0
    assert result["aggregates"]["graph_rag"]["mrr_at_k"] == 1.0
    assert result["aggregates"]["flat_rag"]["document_accuracy_at_k"] is True
    assert result["answer_faithfulness_evaluated"] is False


def test_rejects_different_corpus_snapshots():
    gold, runs = fixtures()
    runs[1]["corpus_snapshot_id"] = "other"
    with pytest.raises(ValueError, match="same frozen corpus_snapshot_id"):
        evaluate(gold, runs)


def test_rejects_missing_paired_mode():
    gold, runs = fixtures()
    runs.pop()
    with pytest.raises(ValueError, match="Missing paired mode runs"):
        evaluate(gold, runs)


def test_rejects_missing_passage_provenance():
    gold, runs = fixtures()
    del runs[0]["retrieved_passages"][0]["document_id"]
    with pytest.raises(ValueError, match="lacks required provenance"):
        evaluate(gold, runs)
