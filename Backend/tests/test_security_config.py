"""Unit tests for production security configuration; no app/database startup."""
import unittest

from app.security_config import (
    get_cors_origins,
    validate_demo_user_configuration,
    validate_secret_key,
)


class SecurityConfigTests(unittest.TestCase):
    def test_production_requires_long_explicit_secret(self):
        with self.assertRaises(RuntimeError):
            validate_secret_key(None, "production")
        with self.assertRaises(RuntimeError):
            validate_secret_key("short", "production")
        self.assertEqual(validate_secret_key("x" * 32, "production"), "x" * 32)

    def test_development_secret_fallback_is_retained(self):
        self.assertEqual(validate_secret_key(None), "CHANGE-THIS-IN-PRODUCTION")

    def test_demo_accounts_disabled_by_default(self):
        validate_demo_user_configuration({})

    def test_demo_accounts_cannot_be_enabled_in_production(self):
        with self.assertRaisesRegex(RuntimeError, "disabled in production"):
            validate_demo_user_configuration({"ENVIRONMENT": "production", "CREATE_DEMO_USERS": "true"})

    def test_demo_passwords_must_be_unique_and_bcrypt_safe(self):
        base = {"CREATE_DEMO_USERS": "true"}
        with self.assertRaisesRegex(RuntimeError, "different password"):
            validate_demo_user_configuration({**base, "DEMO_ADMIN_PASSWORD": "same-password-1", "DEMO_OFFICER_PASSWORD": "same-password-1", "DEMO_ANALYST_PASSWORD": "different-password-2"})
        with self.assertRaisesRegex(RuntimeError, "72-byte"):
            validate_demo_user_configuration({**base, "DEMO_ADMIN_PASSWORD": "a" * 73, "DEMO_OFFICER_PASSWORD": "officer-password", "DEMO_ANALYST_PASSWORD": "analyst-password"})

    def test_demo_passwords_accept_valid_configuration(self):
        validate_demo_user_configuration({"CREATE_DEMO_USERS": "true", "DEMO_ADMIN_PASSWORD": "admin-password-1", "DEMO_OFFICER_PASSWORD": "officer-password-2", "DEMO_ANALYST_PASSWORD": "analyst-password-3"})

    def test_production_cors_requires_explicit_exact_https_origins(self):
        with self.assertRaises(RuntimeError):
            get_cors_origins({"ENVIRONMENT": "production"})
        with self.assertRaises(RuntimeError):
            get_cors_origins({"ENVIRONMENT": "production", "CORS_ORIGINS": "*"})
        with self.assertRaises(RuntimeError):
            get_cors_origins({"ENVIRONMENT": "production", "CORS_ORIGINS": "https://example.com/path"})
        self.assertEqual(get_cors_origins({"ENVIRONMENT": "production", "CORS_ORIGINS": "https://example.com,https://app.example.com"}), ["https://example.com", "https://app.example.com"])

    def test_development_cors_defaults_remain_available(self):
        self.assertIn("http://localhost:5173", get_cors_origins({}))


    def test_production_cors_rejects_malformed_hosts_ports_and_wildcards(self):
        invalid_origins = (
            "https://*.example.com",
            "https://example.com:abc",
            "https://example.com:70000",
            "https://example.com:0",
            "https://exa mple.com",
            "https://example.com,",
            "https://example..com",
            "https://-example.com",
            "https://example-.com",
        )
        for origin in invalid_origins:
            with self.subTest(origin=origin), self.assertRaises(RuntimeError):
                get_cors_origins({"ENVIRONMENT": "production", "CORS_ORIGINS": origin})

    def test_production_cors_accepts_a_distinct_exact_hostname(self):
        self.assertEqual(
            get_cors_origins({
                "ENVIRONMENT": "production",
                "CORS_ORIGINS": "https://example.com.evil",
            }),
            ["https://example.com.evil"],
        )

    def test_production_cors_accepts_valid_https_host_and_port(self):
        self.assertEqual(
            get_cors_origins({
                "ENVIRONMENT": "production",
                "CORS_ORIGINS": "https://example.com:8443",
            }),
            ["https://example.com:8443"],
        )


if __name__ == "__main__":
    unittest.main()
