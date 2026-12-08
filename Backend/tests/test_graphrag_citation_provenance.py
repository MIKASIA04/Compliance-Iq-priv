"""Offline regression tests for GraphRAG citation provenance.

All external retrieval and Neo4j helpers are mocked. These tests never connect
to ChromaDB, Neo4j, or a generation provider.
"""
import unittest
from unittest.mock import patch

from ml import chatbot


class GraphRAGCitationProvenanceTests(unittest.TestCase):
    @patch("ml.chatbot._call_groq", return_value="The current direction requires identity verification [RBI KYC 2025 — Section 10].")
    @patch("ml.chatbot._get_current_regulation_chunks")
    @patch("ml.chatbot._get_regulation_details")
    @patch("ml.chatbot._get_current_version", return_value="rbi_kyc_2025")
    @patch("ml.chatbot._get_collection")
    def test_citation_metadata_matches_current_chunks_used(
        self, get_collection, get_current_version, get_details,
        get_current_chunks, call_groq
    ):
        class Collection:
            def query(self, **kwargs):
                return {
                    "documents": [["Old wording from a superseded direction."]],
                    "metadatas": [[{
                        "source": "RBI KYC 2016",
                        "section": "Section 10",
                        "regulation_id": "rbi_kyc_2016",
                    }]],
                }

        get_collection.return_value = Collection()
        get_details.return_value = {
            "id": "rbi_kyc_2025",
            "name": "RBI KYC Master Direction 2025",
            "year": 2025,
            "status": "current",
        }
        get_current_chunks.return_value = (
            ["Current wording requiring identity verification."],
            [{
                "source": "RBI KYC 2025",
                "section": "Section 10",
                "regulation_id": "rbi_kyc_2025",
                "year": 2025,
                "status": "current",
            }],
        )

        result = chatbot.answer_question("How is identity verified?", use_graph=True)

        self.assertEqual(result["retrieval_mode"], "graph_rag")
        self.assertEqual(len(result["citations"]), 1)
        citation = result["citations"][0]
        self.assertEqual(citation["source"], "RBI KYC 2025")
        self.assertEqual(citation["section"], "Section 10")
        self.assertEqual(citation["original_regulation_id"], "rbi_kyc_2016")
        self.assertEqual(citation["current_regulation_id"], "rbi_kyc_2025")
        self.assertEqual(citation["status"], "current")
        self.assertEqual(result["sources"], ["RBI KYC 2025"])
        self.assertTrue(result["citation_screening"]["all_citations_mapped"])
        get_current_version.assert_called_once_with("rbi_kyc_2016")
        get_current_chunks.assert_called_once()

    @patch("ml.chatbot._call_groq", return_value="The older direction may be relevant [RBI KYC 2016 — Section 10].")
    @patch("ml.chatbot._get_current_regulation_chunks", return_value=([], []))
    @patch("ml.chatbot._get_regulation_details", return_value={
        "id": "rbi_kyc_2025",
        "name": "RBI KYC Master Direction 2025",
        "year": 2025,
        "status": "current",
    })
    @patch("ml.chatbot._get_current_version", return_value="rbi_kyc_2025")
    @patch("ml.chatbot._get_collection")
    def test_fallback_is_explicitly_marked_when_current_text_missing(
        self, get_collection, get_current_version, get_details,
        get_current_chunks, call_groq
    ):
        class Collection:
            def query(self, **kwargs):
                return {
                    "documents": [["Older direction text."]],
                    "metadatas": [[{
                        "source": "RBI KYC 2016",
                        "section": "Section 10",
                        "regulation_id": "rbi_kyc_2016",
                    }]],
                }

        get_collection.return_value = Collection()
        result = chatbot.answer_question("What did the older direction say?", use_graph=True)
        citation = result["citations"][0]
        self.assertEqual(citation["original_regulation_id"], "rbi_kyc_2016")
        self.assertEqual(citation["current_regulation_id"], "rbi_kyc_2025")
        self.assertEqual(citation["status"], "current_text_unavailable")
        self.assertEqual(citation["retrieval_mode"], "graph_rag_fallback")
        self.assertIn("RBI KYC 2016", result["sources"])


if __name__ == "__main__":
    unittest.main()
