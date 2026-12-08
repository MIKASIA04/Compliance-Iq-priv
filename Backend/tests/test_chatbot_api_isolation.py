"""Ensure the HTTP chatbot endpoint does not invoke Neo4j-backed retrieval.

The answer function is mocked; this test does not connect to ChromaDB, Neo4j,
or any external generation provider.
"""
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.database import get_db
from app.main import app, get_current_user


class ChatbotAPIIsolationTests(unittest.TestCase):
    def setUp(self):
        def override_db():
            yield None

        app.dependency_overrides[get_db] = override_db
        app.dependency_overrides[get_current_user] = lambda: object()
        self.client = TestClient(app)

    def tearDown(self):
        app.dependency_overrides.clear()

    @patch("ml.chatbot.answer_question")
    def test_http_endpoint_uses_flat_retrieval_without_graph(self, answer_question):
        answer_question.return_value = {
            "question": "Explain KYC",
            "answer": "Review identity documents.",
            "sources": [],
            "citations": [],
            "retrieval_mode": "flat_rag",
            "found_in_regulations": True,
        }

        response = self.client.post(
            "/chatbot/ask",
            json={"question": "Explain KYC"},
        )

        self.assertEqual(response.status_code, 200)
        answer_question.assert_called_once_with("Explain KYC", use_graph=False)
        self.assertEqual(response.json()["retrieval_mode"], "flat_rag")


if __name__ == "__main__":
    unittest.main()
