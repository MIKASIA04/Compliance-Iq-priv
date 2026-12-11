import pytest

from data.eval.audit_kyc_2025_offline_anchors import audit


VERSION = "current_consolidated_updated_2026-11-27_with_amendment_lineage_recorded"


def corpus(text="The bank shall allot a Unique Customer Identification Code to each customer."):
    return {
        "corpus_type": "isolated_offline_evaluation_only",
        "source_version": "current_consolidated_updated_2026-11-27",
        "records": [{
            "source_id": "rbi_kyc_commercial_banks_2025",
            "source_version": VERSION,
            "paragraph_index": 12,
            "paragraph_label": "12",
            "chunk_id": "fixture-12",
            "text": text,
        }],
    }


def questions(anchor="Unique Customer Identification Code to each customer"):
    return [{
        "id": "K13", "family": "kyc",
        "question": "When is a UCIC allotted?",
        "anchors_current": [anchor],
    }]


def test_exact_phrase_is_reported_as_context_review_not_legal_pass():
    result = audit(questions(), corpus())
    row = result["records"][0]
    assert row["exact_match"] is True
    assert row["status"] == "EXACT_PHRASE_PRESENT_REVIEW_CONTEXT"
    assert row["candidate_paragraph_index"] == 12
    assert row["human_review"] == "REQUIRED"
    assert result["human_semantic_legal_validation"] == "NOT_PERFORMED"
    assert result["retrieval_evaluation_performed"] is False


def test_lexical_candidate_is_not_reported_as_exact_match():
    result = audit(questions("Unique Customer Identification Code customer allot"), corpus())
    row = result["records"][0]
    assert row["exact_match"] is False
    assert row["status"] == "LEXICAL_CANDIDATE_REVIEW_CONTEXT"


def test_wrong_source_or_version_fails_closed():
    bad = corpus()
    bad["records"][0]["source_id"] = "rbi_kyc_2016"
    with pytest.raises(ValueError, match="unexpected source_id"):
        audit(questions(), bad)
    bad = corpus()
    bad["source_version"] = "2016"
    with pytest.raises(ValueError, match="unexpected source version"):
        audit(questions(), bad)


def test_non_isolated_corpus_is_rejected():
    bad = corpus()
    bad["corpus_type"] = "live"
    with pytest.raises(ValueError, match="non-isolated"):
        audit(questions(), bad)
