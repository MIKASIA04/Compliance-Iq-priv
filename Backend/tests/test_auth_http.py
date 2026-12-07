"""HTTP-level authentication and authorization tests for the FastAPI app.

Uses TestClient and a disposable in-memory SQLite database. No production DB,
Neo4j instance, ML artifacts, or application startup provisioning is used.
"""
import unittest
from datetime import datetime, timedelta

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Alert, AuditLog, Base, User, get_db
from app.main import app, hash_password


class TestAuthHTTP(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.Session = sessionmaker(bind=self.engine, autoflush=False, autocommit=False)
        Base.metadata.create_all(bind=self.engine)

        with self.Session() as db:
            db.add_all([
                User(
                    id="http-analyst",
                    email="analyst@example.test",
                    hashed_password=hash_password("AnalystPassword@2026"),
                    role="analyst",
                    is_active=True,
                ),
                User(
                    id="http-officer",
                    email="officer@example.test",
                    hashed_password=hash_password("OfficerPassword@2026"),
                    role="officer",
                    is_active=True,
                ),
            ])
            db.commit()

        def override_get_db():
            db = self.Session()
            try:
                yield db
            finally:
                db.close()

        app.dependency_overrides[get_db] = override_get_db
        self.client = TestClient(app)

    def tearDown(self):
        self.client.close()
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def token_for(self, email, password):
        response = self.client.post(
            "/auth/login",
            data={"username": email, "password": password},
        )
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()["access_token"]

    def test_login_http_form_and_profile_with_bearer_token(self):
        token = self.token_for("analyst@example.test", "AnalystPassword@2026")
        response = self.client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(response.json()["email"], "analyst@example.test")
        self.assertEqual(response.json()["role"], "analyst")

    def test_missing_and_invalid_tokens_are_rejected(self):
        missing = self.client.get("/auth/me")
        invalid = self.client.get(
            "/auth/me",
            headers={"Authorization": "Bearer not-a-valid-jwt"},
        )
        self.assertEqual(missing.status_code, 401)
        self.assertEqual(invalid.status_code, 401)

    def test_analyst_cannot_resolve_alert_over_http(self):
        with self.Session() as db:
            db.add(Alert(
                id="http-alert",
                transaction_id="tx-http",
                risk_level="high",
                violation_type="test finding",
                status="open",
            ))
            db.commit()

        token = self.token_for("analyst@example.test", "AnalystPassword@2026")
        response = self.client.put(
            "/alerts/http-alert/resolve",
            json={"notes": "Attempted by analyst"},
            headers={"Authorization": f"Bearer {token}"},
        )
        self.assertEqual(response.status_code, 403)

        with self.Session() as db:
            alert = db.query(Alert).filter_by(id="http-alert").one()
            self.assertEqual(alert.status, "open")

    def test_officer_can_resolve_alert_over_http(self):
        with self.Session() as db:
            db.add(Alert(
                id="officer-alert",
                transaction_id="tx-officer",
                risk_level="high",
                violation_type="test finding",
                status="open",
            ))
            db.commit()

        token = self.token_for("officer@example.test", "OfficerPassword@2026")
        response = self.client.put(
            "/alerts/officer-alert/resolve",
            json={"notes": "Reviewed by officer"},
            headers={"Authorization": f"Bearer {token}"},
        )
        self.assertEqual(response.status_code, 200, response.text)

        with self.Session() as db:
            alert = db.query(Alert).filter_by(id="officer-alert").one()
            self.assertEqual(alert.status, "resolved")
            self.assertEqual(alert.resolution_notes, "Reviewed by officer")
            db.query(AuditLog).filter_by(action="alert_resolved").one()

    def test_deactivated_user_token_is_rejected_on_next_request(self):
        token = self.token_for("analyst@example.test", "AnalystPassword@2026")
        with self.Session() as db:
            user = db.query(User).filter_by(id="http-analyst").one()
            user.is_active = False
            db.commit()

        response = self.client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        self.assertEqual(response.status_code, 403)

    def test_cors_allows_configured_frontend_origin(self):
        response = self.client.options(
            "/auth/me",
            headers={
                "Origin": "http://localhost:5173",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Headers": "authorization",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.headers.get("access-control-allow-origin"),
            "http://localhost:5173",
        )

    def test_cors_does_not_reflect_unconfigured_origin(self):
        response = self.client.options(
            "/auth/me",
            headers={
                "Origin": "https://attacker.invalid",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Headers": "authorization",
            },
        )
        self.assertNotEqual(
            response.headers.get("access-control-allow-origin"),
            "https://attacker.invalid",
        )

    def test_expired_jwt_is_rejected(self):
        from app.main import ALGORITHM, SECRET_KEY
        from jose import jwt

        expired = jwt.encode(
            {
                "sub": "http-analyst",
                "email": "analyst@example.test",
                "role": "analyst",
                "exp": datetime.utcnow() - timedelta(minutes=1),
            },
            SECRET_KEY,
            algorithm=ALGORITHM,
        )
        response = self.client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {expired}"},
        )
        self.assertEqual(response.status_code, 401)


if __name__ == "__main__":
    unittest.main()
