"""Regression tests for strict ComplianceIQ API request schemas."""
import unittest
from pydantic import ValidationError
from app.main import CreateUserRequest, TransactionCheckRequest, ChatbotRequest


class RequestSchemaTests(unittest.TestCase):
    def test_email_is_normalized(self):
        obj = CreateUserRequest(email=" Analyst@Example.com ", password="unique-password-2026")
        self.assertEqual(obj.email, "analyst@example.com")

    def test_rejects_invalid_email_and_role(self):
        for data in (
            {"email": "not-email", "password": "unique-password-2026"},
            {"email": "a@example.com", "password": "unique-password-2026", "role": "root"},
        ):
            with self.subTest(data=data), self.assertRaises(ValidationError):
                CreateUserRequest(**data)

    def test_bcrypt_utf8_byte_limit(self):
        CreateUserRequest(email="a@example.com", password="é" * 36)
        with self.assertRaises(ValidationError):
            CreateUserRequest(email="a@example.com", password="é" * 37)

    def payload(self):
        return {
            "sender_account": " ACC001 ", "receiver_account": "ACC002",
            "amount": 100.5, "transaction_type": "transfer",
            "hour_of_day": 12, "tx_count_7d": 1, "kyc_verified": False,
        }

    def test_requires_explicit_kyc_status(self):
        data = self.payload()
        del data["kyc_verified"]
        with self.assertRaises(ValidationError):
            TransactionCheckRequest(**data)

    def test_validates_transaction_boundaries(self):
        obj = TransactionCheckRequest(**self.payload())
        self.assertEqual(obj.sender_account, "ACC001")
        for field, value in (("amount", 0), ("amount", float("nan")),
                             ("hour_of_day", 24), ("tx_count_7d", -1),
                             ("transaction_type", "unknown"),
                             ("sender_account", "   ")):
            data = self.payload()
            data[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValidationError):
                TransactionCheckRequest(**data)

    def test_chatbot_question_is_trimmed_and_bounded(self):
        obj = ChatbotRequest(question="  Explain KYC  ")
        self.assertEqual(obj.question, "Explain KYC")
        for question in ("  ", "x" * 4001):
            with self.subTest(question=question[:10]), self.assertRaises(ValidationError):
                ChatbotRequest(question=question)


if __name__ == "__main__":
    unittest.main()
