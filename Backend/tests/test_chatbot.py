"""Offline tests for chatbot retrieval orchestration.

All ChromaDB, Neo4j and LLM dependencies are mocked. These tests do not
rebuild or modify the knowledge base or existing Neo4j graph.
"""
import os
import unittest
from unittest.mock import patch

from ml import chatbot


class FakeCollection:
    def query(self, **kwargs):
        return {
            "documents": [["Retrieved regulation text"]],
            "metadatas": [[
                {
                    "source": "RBI KYC Master Direction",
                    "section": "Section 5",
                    "regulation_id": "rbi_kyc_2016",
                }
            ]],
        }


class TestChatbotRetrieval(unittest.TestCase):
    def test_missing_vectorstore_returns_controlled_not_ready_response(self):
        with patch.object(chatbot, "_get_collection", return_value=None):
            result = chatbot.answer_question("What is KYC?")
        self.assertFalse(result["found_in_regulations"])
        self.assertEqual(result["sources"], [])
        self.assertIn("knowledge base", result["answer"].lower())

    def test_missing_vectorstore_does_not_recommend_rebuilding_assets(self):
        with patch.object(chatbot, "_get_collection", return_value=None):
            result = chatbot.answer_question("What is KYC?")
        self.assertIn("Restore or reconnect", result["answer"])
        self.assertNotIn("build_vectorstore", result["answer"])
        self.assertFalse(result["found_in_regulations"])

    def test_groq_failure_does_not_expose_provider_exception(self):
        with patch.dict(os.environ, {"GROQ_API_KEY": "ci-test-key"}):
            with patch("requests.post", side_effect=RuntimeError("sensitive provider response")):
                result = chatbot._call_groq("What is KYC?", "Retrieved regulation text")
        self.assertNotIn("sensitive provider response", result)
        self.assertIn("AI answer generation is temporarily unavailable", result)
        self.assertIn("Retrieved regulation text", result)

    @patch.object(chatbot, "_call_groq", return_value="Grounded answer [RBI KYC Master Direction].")
    @patch.object(chatbot, "_get_collection", return_value=FakeCollection())
    def test_flat_rag_returns_source_and_citation(self, collection, llm):
        result = chatbot.answer_question("What is KYC?", use_graph=False)
        self.assertTrue(result["found_in_regulations"])
        self.assertEqual(result["retrieval_mode"], "flat_rag")
        self.assertEqual(result["sources"], ["RBI KYC Master Direction"])
        self.assertEqual(result["citations"][0]["section"], "Section 5")
        self.assertIn("Retrieved regulation text", llm.call_args.args[1])

    @patch.object(chatbot, "_call_groq", return_value="Current regulation answer.")
    @patch.object(chatbot, "_get_current_regulation_chunks", return_value=([], []))
    @patch.object(chatbot, "_get_regulation_details", return_value=None)
    @patch.object(chatbot, "_get_current_version", side_effect=lambda value: value)
    @patch.object(chatbot, "_get_collection", return_value=FakeCollection())
    def test_graph_rag_falls_back_to_original_text_when_current_chunk_missing(
        self, collection, version, details, current_chunks, llm
    ):
        result = chatbot.answer_question("What is KYC?", use_graph=True)
        self.assertTrue(result["found_in_regulations"])
        self.assertEqual(result["retrieval_mode"], "graph_rag")
        self.assertEqual(result["citations"][0]["original_regulation_id"], "rbi_kyc_2016")
        self.assertIn("Retrieved regulation text", llm.call_args.args[1])

    @patch.object(chatbot, "_call_groq", return_value="Fallback answer.")
    @patch.object(chatbot, "_get_current_version", return_value=None)
    @patch.object(chatbot, "_get_collection", return_value=FakeCollection())
    def test_graph_resolution_failure_is_marked_unknown_and_does_not_claim_current(
        self, collection, version, llm
    ):
        result = chatbot.answer_question("What is KYC?", use_graph=True)
        self.assertTrue(result["found_in_regulations"])
        self.assertEqual(result["retrieval_mode"], "graph_rag_fallback")
        citation = result["citations"][0]
        self.assertEqual(citation["status"], "unknown")
        self.assertEqual(citation["current_regulation_id"], "")
        self.assertEqual(citation["retrieval_mode"], "graph_rag_fallback")
        self.assertIn("CURRENT STATUS NOT VERIFIED", llm.call_args.args[1])


    @patch.object(chatbot, "_call_groq", return_value="No answer.")
    @patch.object(chatbot, "_get_collection", return_value=FakeCollection())
    def test_flat_rag_marks_citation_mode(self, collection, llm):
        result = chatbot.answer_question("What is KYC?", use_graph=False)
        self.assertEqual(result["citations"][0]["retrieval_mode"], "flat_rag")


if __name__ == "__main__":
    unittest.main()
