"""Focused request-schema regression tests for ComplianceIQ.

Run from Backend/ with the project environment active:
    python -m unittest discover -s tests -v

These tests do not start the API, connect to Neo4j, or load/modify model artifacts.
"""
import unittest

from pydantic import ValidationError

from app.main import (
    ChatbotRequest,
    CreateUserRequest,
    TransactionCheckRequest,
    password_fits_bcrypt,
)


class TestPasswordBoundary(unittest.TestCase):
    def test_accepts_password_at_bcrypt_byte_limit(self):
        self.assertTrue(password_fits_bcrypt("a" * 72))

    def test_rejects_password_over_bcrypt_byte_limit(self):
        self.assertFalse(password_fits_bcrypt("é" * 37))


class TestCreateUserRequest(unittest.TestCase):
    def test_normalizes_email_and_accepts_valid_role(self):
        request = CreateUserRequest(
            email="  Analyst@Example.com ",
            password="A-unique-password-2026",
            role="analyst",
        )
        self.assertEqual(request.email, "analyst@example.com")
        self.assertEqual(request.role, "analyst")

    def test_rejects_malformed_email(self):
        with self.assertRaises(ValidationError):
            CreateUserRequest(
                email="not-an-email",
                password="A-unique-password-2026",
            )

    def test_rejects_short_password(self):
        with self.assertRaises(ValidationError):
            CreateUserRequest(email="user@example.com", password="short")

    def test_rejects_password_over_bcrypt_utf8_byte_limit(self):
        # 37 two-byte characters exceed the 72-byte bcrypt limit while fitting the character limit.
        with self.assertRaises(ValidationError):
            CreateUserRequest(email="user@example.com", password="é" * 37)

    def test_accepts_password_at_bcrypt_utf8_byte_limit(self):
        request = CreateUserRequest(
            email="user@example.com",
            password="é" * 36,
        )
        self.assertEqual(len(request.password.encode("utf-8")), 72)


class TestTransactionCheckRequest(unittest.TestCase):
    def valid_payload(self):
        return {
            "sender_account": "ACC001",
            "receiver_account": "ACC002",
            "amount": 12500.50,
            "transaction_type": "transfer",
            "hour_of_day": 12,
            "tx_count_7d": 2,
            "kyc_verified": True,
        }

    def test_requires_explicit_kyc_status(self):
        payload = self.valid_payload()
        payload.pop("kyc_verified")
        with self.assertRaises(ValidationError):
            TransactionCheckRequest(**payload)

    def test_accepts_valid_transaction(self):
        request = TransactionCheckRequest(**self.valid_payload())
        self.assertEqual(request.hour_of_day, 12)
        self.assertGreater(request.amount, 0)

    def test_rejects_zero_or_negative_amount(self):
        for amount in (0, -1):
            payload = self.valid_payload()
            payload["amount"] = amount
            with self.subTest(amount=amount), self.assertRaises(ValidationError):
                TransactionCheckRequest(**payload)

    def test_rejects_non_finite_amount(self):
        for amount in (float("nan"), float("inf"), float("-inf")):
            payload = self.valid_payload()
            payload["amount"] = amount
            with self.subTest(amount=amount), self.assertRaises(ValidationError):
                TransactionCheckRequest(**payload)

    def test_rejects_out_of_range_hour(self):
        payload = self.valid_payload()
        payload["hour_of_day"] = 24
        with self.assertRaises(ValidationError):
            TransactionCheckRequest(**payload)

    def test_rejects_unknown_transaction_type(self):
        payload = self.valid_payload()
        payload["transaction_type"] = "unknown"
        with self.assertRaises(ValidationError):
            TransactionCheckRequest(**payload)

    def test_rejects_blank_account_identifiers(self):
        payload = self.valid_payload()
        payload["sender_account"] = "   "
        with self.assertRaises(ValidationError):
            TransactionCheckRequest(**payload)


class TestChatbotRequest(unittest.TestCase):
    def test_rejects_too_short_question(self):
        with self.assertRaises(ValidationError):
            ChatbotRequest(question="hi")

    def test_accepts_normal_question(self):
        request = ChatbotRequest(question="What is the KYC requirement?")
        self.assertIn("KYC", request.question)

    def test_rejects_whitespace_only_question(self):
        with self.assertRaises(ValidationError):
            ChatbotRequest(question="   ")


if __name__ == "__main__":
    unittest.main()
