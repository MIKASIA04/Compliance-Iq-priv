"""Authentication/session regression tests using isolated SQLite."""
import unittest
from datetime import datetime, timedelta

from fastapi.testclient import TestClient
from jose import jwt
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from unittest.mock import patch

from app.database import AuditLog, Base, User, get_db
from app.main import ALGORITHM, SECRET_KEY, app, get_current_user


class TestAuthenticationSessions(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.Session = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        Base.metadata.create_all(bind=self.engine)

        def override_get_db():
            db = self.Session()
            try:
                yield db
            finally:
                db.close()

        app.dependency_overrides[get_db] = override_get_db
        self.client = TestClient(app)
        with self.Session() as db:
            db.add(User(
                id="auth-test-user",
                email="auth@example.test",
                hashed_password="not-used",
                role="analyst",
                is_active=True,
            ))
            db.commit()

    def tearDown(self):
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def token(self, *, subject="auth-test-user", expires=datetime.utcnow() + timedelta(hours=1)):
        return jwt.encode(
            {"sub": subject, "exp": expires},
            SECRET_KEY,
            algorithm=ALGORITHM,
        )

    def test_valid_token_returns_database_backed_profile(self):
        response = self.client.get(
            "/auth/me", headers={"Authorization": f"Bearer {self.token()}"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["email"], "auth@example.test")
        self.assertEqual(response.json()["role"], "analyst")

    def test_invalid_and_expired_tokens_are_rejected(self):
        invalid = self.client.get(
            "/auth/me", headers={"Authorization": "Bearer not-a-jwt"}
        )
        expired = self.client.get(
            "/auth/me",
            headers={"Authorization": f"Bearer {self.token(expires=datetime.utcnow() - timedelta(minutes=1))}"},
        )
        self.assertEqual(invalid.status_code, 401)
        self.assertEqual(expired.status_code, 401)

    def test_deactivated_user_token_is_rejected(self):
        with self.Session() as db:
            user = db.query(User).filter_by(id="auth-test-user").one()
            user.is_active = False
            db.commit()
        response = self.client.get(
            "/auth/me", headers={"Authorization": f"Bearer {self.token()}"}
        )
        self.assertEqual(response.status_code, 403)

    def test_unknown_account_login_is_audited_without_logging_identifier(self):
        response = self.client.post(
            "/auth/login",
            data={"username": "not-present@example.test", "password": "wrong-password"},
        )
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json()["detail"], "Invalid email or password.")
        with self.Session() as db:
            events = db.query(AuditLog).filter_by(
                action="login_failed_unknown_user"
            ).all()
            self.assertEqual(len(events), 1)
            self.assertIsNone(events[0].user_id)
            self.assertEqual(events[0].detail, "Failed login for an unrecognized account identifier.")
            self.assertNotIn("not-present@example.test", events[0].detail)
            self.assertIsNotNone(events[0].ip_address)

    @patch("app.main.verify_password", return_value=False)
    def test_fifth_failed_login_locks_account(self, _verify):
        statuses = []
        for _ in range(5):
            response = self.client.post(
                "/auth/login",
                data={"username": "auth@example.test", "password": "wrong-password"},
            )
            statuses.append(response.status_code)
        self.assertEqual(statuses, [401, 401, 401, 401, 429])
        with self.Session() as db:
            user = db.query(User).filter_by(id="auth-test-user").one()
            self.assertIsNotNone(user.locked_until)
            self.assertEqual(user.failed_login_count, 0)
            lockout_events = db.query(AuditLog).filter_by(
                action="login_locked", user_id="auth-test-user"
            ).all()
            self.assertEqual(len(lockout_events), 1)
            self.assertIn("15 minutes", lockout_events[0].detail)

    @patch("app.main.verify_password", return_value=True)
    def test_locked_account_cannot_login_even_with_correct_password(self, _verify):
        with self.Session() as db:
            user = db.query(User).filter_by(id="auth-test-user").one()
            user.locked_until = datetime.utcnow() + timedelta(minutes=10)
            db.commit()
        response = self.client.post(
            "/auth/login",
            data={"username": "auth@example.test", "password": "correct-password"},
        )
        self.assertEqual(response.status_code, 429)

    @patch("app.main.verify_password", return_value=True)
    def test_successful_login_resets_failure_counter_and_lock(self, _verify):
        with self.Session() as db:
            user = db.query(User).filter_by(id="auth-test-user").one()
            user.failed_login_count = 3
            user.locked_until = datetime.utcnow() - timedelta(minutes=1)
            db.commit()
        response = self.client.post(
            "/auth/login",
            data={"username": "auth@example.test", "password": "correct-password"},
        )
        self.assertEqual(response.status_code, 200)
        with self.Session() as db:
            user = db.query(User).filter_by(id="auth-test-user").one()
            self.assertEqual(user.failed_login_count, 0)
            self.assertIsNone(user.locked_until)
            self.assertIsNotNone(user.last_login_at)
            self.assertGreater(db.query(AuditLog).filter_by(action="login_success").count(), 0)


if __name__ == "__main__":
    unittest.main()
