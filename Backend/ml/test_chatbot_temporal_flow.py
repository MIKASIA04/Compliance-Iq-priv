"""Offline chatbot routing tests; no ChromaDB, Neo4j or Gemini service."""
from datetime import date
from unittest.mock import patch

from ml import chatbot


class FakeCollection:
    def __init__(self, initial_id="rbi_kyc_2016"):
        self.initial_id = initial_id
        self.queries = []

    def query(self, query_texts, n_results, where=None):
        self.queries.append({"query": query_texts[0], "where": where})
        regulation_id = where.get("regulation_id") if where else self.initial_id
        if regulation_id == "rbi_kyc_2016":
            return {
                "documents": [["2016 KYC source passage"]],
                "metadatas": [[{"source": "RBI KYC 2016", "section": "2", "regulation_id": regulation_id}]],
            }
        if regulation_id == "rbi_kyc_2025":
            return {
                "documents": [["2025 commercial bank KYC source passage"]],
                "metadatas": [[{"source": "RBI KYC 2025", "section": "3", "regulation_id": regulation_id}]],
            }
        if regulation_id in {"dpdp_2023", "dpdp_rules_2025"}:
            return {
                "documents": [["DPDP source passage; commencement must be checked"]],
                "metadatas": [[{"source": "DPDP Act", "section": "1", "regulation_id": regulation_id}]],
            }
        return {"documents": [[]], "metadatas": [[]]}


def run_question(collection, **kwargs):
    with patch.object(chatbot, "_get_collection", return_value=collection), patch.object(
        chatbot, "_call_gemini", return_value="The institution must verify identity [RBI KYC 2025 — 3]."
    ):
        return chatbot.answer_question("What is the KYC requirement?", **kwargs)


def test_commercial_bank_gets_2025_kyc_passage_after_effective_date():
    collection = FakeCollection()
    result = run_question(
        collection,
        use_graph=False,
        as_of=date(2025, 12, 1),
        institution="commercial_bank",
    )
    assert result["found_in_regulations"]
    assert result["retrieval_mode"] == "registry_temporal_rag"
    assert result["citations"][0]["current_regulation_id"] == "rbi_kyc_2025"
    assert collection.queries[-1]["where"] == {"regulation_id": "rbi_kyc_2025"}


def test_small_finance_bank_keeps_2016_kyc_instrument():
    collection = FakeCollection()
    result = run_question(
        collection,
        use_graph=False,
        as_of=date(2025, 12, 1),
        institution="sfb",
    )
    assert result["found_in_regulations"]
    assert result["citations"][0]["current_regulation_id"] == "rbi_kyc_2016"
    assert collection.queries[-1]["where"] == {"regulation_id": "rbi_kyc_2016"}


def test_unknown_institution_withholds_commercial_bank_only_direction():
    collection = FakeCollection(initial_id="rbi_kyc_2025")
    result = run_question(
        collection,
        use_graph=False,
        as_of=date(2025, 12, 1),
        institution="unknown_entity",
    )
    assert not result["found_in_regulations"]
    assert result["answer_status"] == "withheld_unverified_or_out_of_scope"
    assert result["citations"][0]["text_withheld"] is True


def test_dpdp_phased_commencement_is_withheld():
    collection = FakeCollection(initial_id="dpdp_2023")
    result = run_question(
        collection,
        use_graph=False,
        as_of=date(2026, 12, 8),
        institution="commercial_bank",
    )
    assert not result["found_in_regulations"]
    assert result["citations"][0]["status"] == "unknown"
    assert result["citations"][0]["text_withheld"] is True


def test_future_successor_is_not_labelled_historical_for_earlier_as_of_date():
    collection = FakeCollection()
    result = run_question(
        collection,
        use_graph=False,
        as_of=date(2025, 11, 27),
        institution="commercial_bank",
        compare_versions=True,
    )
    assert result["found_in_regulations"]
    assert result["citations"][0]["current_regulation_id"] == "rbi_kyc_2016"
    assert not result["version_comparison_included"]
    assert result["historical_comparison"] == []


def test_historical_passage_is_returned_separately_from_answer_context():
    collection = FakeCollection()
    result = run_question(
        collection,
        use_graph=False,
        as_of=date(2025, 12, 1),
        institution="commercial_bank",
        compare_versions=True,
    )
    assert result["version_comparison_included"]
    assert result["historical_comparison"]
    assert all(item["label"] == "historical_not_current_authority" for item in result["historical_comparison"])
    assert "2016 KYC source passage" not in result["answer"]
