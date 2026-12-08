"""Offline tests for report-only citation screening in chatbot responses."""
import unittest
from unittest.mock import patch

from ml import chatbot


class FakeCollection:
    def query(self, **kwargs):
        return {
            "documents": [[
                "A regulated entity shall verify customer identity using official documents."
            ]],
            "metadatas": [[{
                "source": "RBI KYC Direction",
                "section": "Section 10",
                "regulation_id": "rbi_kyc_2025",
            }]],
        }


class ChatbotCitationScreeningTests(unittest.TestCase):
    @patch("ml.chatbot._call_groq")
    @patch("ml.chatbot._get_collection", return_value=FakeCollection())
    def test_flat_rag_response_includes_report_only_screen(self, _collection, groq):
        groq.return_value = (
            "A regulated entity shall verify customer identity "
            "[RBI KYC Direction — Section 10]."
        )
        result = chatbot.answer_question("How is identity verified?", use_graph=False)

        self.assertIn("citation_screening", result)
        screen = result["citation_screening"]
        self.assertEqual(screen["method"], "claim_level_lexical_and_citation_screen")
        self.assertTrue(screen["citation_complete"])
        self.assertTrue(screen["all_citations_mapped"])
        self.assertTrue(screen["is_lexically_supported"])
        self.assertEqual(screen["checked_claims"], 1)
        self.assertIn("do not establish semantic entailment", screen["limitation"])

    @patch("ml.chatbot._get_collection", return_value=None)
    def test_unavailable_knowledge_base_still_returns_screen(self, _collection):
        result = chatbot.answer_question("What is KYC?", use_graph=False)
        self.assertIn("citation_screening", result)
        self.assertFalse(result["citation_screening"]["citation_complete"])


if __name__ == "__main__":
    unittest.main()
