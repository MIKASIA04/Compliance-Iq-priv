"""Authentication and alert-lifecycle tests using disposable SQLite only."""
import unittest
from unittest.mock import patch
from datetime import datetime, timedelta
from types import SimpleNamespace

from fastapi import HTTPException, Request
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app import main
from app.database import Alert, AuditLog, Base, User


def fake_request():
    return Request({
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": "POST",
        "scheme": "http",
        "path": "/auth/login",
        "raw_path": b"/auth/login",
        "query_string": b"",
        "headers": [],
        "client": ("127.0.0.1", 43210),
        "server": ("testserver", 80),
    })


class TestAuthenticationAndAlertLifecycle(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.Session = sessionmaker(bind=self.engine, autoflush=False, autocommit=False)
        Base.metadata.create_all(bind=self.engine)
        self.db = self.Session()
        self.password = "SecureTestPassword@2026"
        self.user = User(
            id="officer-1",
            email="officer@example.com",
            hashed_password=main.hash_password(self.password),
            role="officer",
            is_active=True,
            failed_login_count=0,
        )
        self.db.add(self.user)
        self.db.commit()

    def tearDown(self):
        self.db.close()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def login(self, username="officer@example.com", password=None):
        form = SimpleNamespace(username=username, password=password or self.password)
        return main.login(form_data=form, req=fake_request(), db=self.db)

    def test_successful_login_issues_jwt_and_audits(self):
        response = self.login()
        self.assertTrue(response.access_token)
        self.assertEqual(response.role, "officer")
        self.db.refresh(self.user)
        self.assertEqual(self.user.failed_login_count, 0)
        self.assertIsNotNone(self.user.last_login_at)
        log = self.db.query(AuditLog).filter_by(action="login_success").one()
        self.assertEqual(log.user_id, self.user.id)

    def test_unknown_account_is_audited_without_creating_user(self):
        with self.assertRaises(HTTPException) as caught:
            self.login(username="missing@example.com", password="WrongPassword123")
        self.assertEqual(caught.exception.status_code, 401)
        self.assertEqual(self.db.query(User).count(), 1)
        log = self.db.query(AuditLog).filter_by(action="login_failed").one()
        self.assertIsNone(log.user_id)
        self.assertEqual(log.ip_address, "127.0.0.1")

    def test_failed_login_increments_counter_and_audits(self):
        with self.assertRaises(HTTPException) as caught:
            self.login(password="WrongPassword123")
        self.assertEqual(caught.exception.status_code, 401)
        self.db.refresh(self.user)
        self.assertEqual(self.user.failed_login_count, 1)
        self.db.query(AuditLog).filter_by(action="login_failed").one()

    def test_fifth_failed_login_locks_account(self):
        for attempt in range(4):
            with self.assertRaises(HTTPException):
                self.login(password="WrongPassword123")
        with self.assertRaises(HTTPException) as caught:
            self.login(password="WrongPassword123")
        self.assertEqual(caught.exception.status_code, 429)
        self.db.refresh(self.user)
        self.assertEqual(self.user.failed_login_count, 0)
        self.assertGreater(self.user.locked_until, datetime.utcnow())
        self.db.query(AuditLog).filter_by(action="login_locked").one()

    def test_locked_account_rejects_even_correct_password(self):
        self.user.locked_until = datetime.utcnow() + timedelta(minutes=5)
        self.db.commit()
        with self.assertRaises(HTTPException) as caught:
            self.login()
        self.assertEqual(caught.exception.status_code, 429)

    def test_oversized_password_is_treated_as_failed_login(self):
        with self.assertRaises(HTTPException) as caught:
            self.login(password="é" * 37)
        self.assertEqual(caught.exception.status_code, 401)
        self.db.refresh(self.user)
        self.assertEqual(self.user.failed_login_count, 1)

    def test_deactivated_user_cannot_login(self):
        self.user.is_active = False
        self.db.commit()
        with self.assertRaises(HTTPException) as caught:
            self.login()
        self.assertEqual(caught.exception.status_code, 403)


    def test_jwt_with_missing_or_non_string_subject_is_rejected(self):
        for subject in (None, "", 123, [], {}):
            token = main.jwt.encode(
                {"sub": subject, "exp": datetime.utcnow() + timedelta(minutes=5)},
                main.SECRET_KEY,
                algorithm=main.ALGORITHM,
            )
            with self.assertRaises(HTTPException) as caught:
                main.get_current_user(token=token, db=self.db)
            self.assertEqual(caught.exception.status_code, 401)

    def add_alert(self, status="open"):
        alert = Alert(
            id="alert-1",
            transaction_id="tx-1",
            risk_level="high",
            violation_type="test finding",
            status=status,
        )
        self.db.add(alert)
        self.db.commit()
        return alert

    def test_resolve_alert_updates_state_and_writes_audit(self):
        self.add_alert()
        response = main.resolve_alert(
            "alert-1",
            main.AlertResolveRequest(notes="Reviewed and documented"),
            current_user=self.user,
            db=self.db,
        )
        self.db.refresh(self.db.query(Alert).filter_by(id="alert-1").one())
        alert = self.db.query(Alert).filter_by(id="alert-1").one()
        self.assertEqual(response["alert_id"], "alert-1")
        self.assertEqual(alert.status, "resolved")
        self.assertEqual(alert.resolved_by, self.user.id)
        self.assertEqual(alert.resolution_notes, "Reviewed and documented")
        self.db.query(AuditLog).filter_by(action="alert_resolved").one()

    def test_cannot_resolve_already_resolved_alert(self):
        self.add_alert(status="resolved")
        with self.assertRaises(HTTPException) as caught:
            main.resolve_alert(
                "alert-1",
                main.AlertResolveRequest(notes=""),
                current_user=self.user,
                db=self.db,
            )
        self.assertEqual(caught.exception.status_code, 400)

    def test_resolve_commit_failure_rolls_back_alert_and_audit(self):
        self.add_alert()
        with patch.object(self.db, "commit", side_effect=RuntimeError("database write failed")):
            with self.assertRaises(HTTPException) as caught:
                main.resolve_alert(
                    "alert-1",
                    main.AlertResolveRequest(notes="Reviewed"),
                    current_user=self.user,
                    db=self.db,
                )
        self.assertEqual(caught.exception.status_code, 503)
        self.db.rollback()
        alert = self.db.query(Alert).filter_by(id="alert-1").one()
        self.assertEqual(alert.status, "open")
        self.assertEqual(self.db.query(AuditLog).filter_by(action="alert_resolved").count(), 0)

    def test_escalate_open_alert_updates_state_and_audits(self):
        self.add_alert()
        response = main.escalate_alert("alert-1", current_user=self.user, db=self.db)
        alert = self.db.query(Alert).filter_by(id="alert-1").one()
        self.assertEqual(response["alert_id"], "alert-1")
        self.assertEqual(alert.status, "escalated")
        self.db.query(AuditLog).filter_by(action="alert_escalated").one()

    def test_resolve_escalated_alert_is_allowed(self):
        self.add_alert(status="escalated")
        response = main.resolve_alert(
            "alert-1",
            main.AlertResolveRequest(notes="Senior review complete"),
            current_user=self.user,
            db=self.db,
        )
        alert = self.db.query(Alert).filter_by(id="alert-1").one()
        self.assertEqual(response["alert_id"], "alert-1")
        self.assertEqual(alert.status, "resolved")
        self.assertEqual(alert.resolution_notes, "Senior review complete")

    def test_escalate_already_escalated_alert_is_rejected(self):
        self.add_alert(status="escalated")
        with self.assertRaises(HTTPException) as caught:
            main.escalate_alert("alert-1", current_user=self.user, db=self.db)
        self.assertEqual(caught.exception.status_code, 400)
        self.assertEqual(
            self.db.query(AuditLog).filter_by(action="alert_escalated").count(),
            0,
        )

    def test_escalate_commit_failure_rolls_back_alert_and_audit(self):
        self.add_alert()
        with unittest.mock.patch.object(self.db, "commit", side_effect=RuntimeError("database write failed")):
            with self.assertRaises(HTTPException) as caught:
                main.escalate_alert("alert-1", current_user=self.user, db=self.db)
        self.assertEqual(caught.exception.status_code, 503)
        self.db.rollback()
        alert = self.db.query(Alert).filter_by(id="alert-1").one()
        self.assertEqual(alert.status, "open")
        self.assertEqual(self.db.query(AuditLog).filter_by(action="alert_escalated").count(), 0)

    def test_cannot_escalate_non_open_alert(self):
        self.add_alert(status="resolved")
        with self.assertRaises(HTTPException) as caught:
            main.escalate_alert("alert-1", current_user=self.user, db=self.db)
        self.assertEqual(caught.exception.status_code, 400)



    def test_successful_login_commit_failure_rolls_back_user_and_audit(self):
        with patch.object(self.db, "commit", side_effect=RuntimeError("database write failed")):
            with self.assertRaises(HTTPException) as caught:
                self.login()
        self.assertEqual(caught.exception.status_code, 503)
        self.db.rollback()
        self.db.refresh(self.user)
        self.assertIsNone(self.user.last_login_at)
        self.assertEqual(self.db.query(AuditLog).filter_by(action="login_success").count(), 0)

    def test_failed_login_commit_failure_rolls_back_counter_and_audit(self):
        with patch.object(self.db, "commit", side_effect=RuntimeError("database write failed")):
            with self.assertRaises(HTTPException) as caught:
                self.login(password="WrongPassword123")
        self.assertEqual(caught.exception.status_code, 503)
        self.db.rollback()
        self.db.refresh(self.user)
        self.assertEqual(self.user.failed_login_count, 0)
        self.assertEqual(self.db.query(AuditLog).filter_by(action="login_failed").count(), 0)

if __name__ == "__main__":
    unittest.main()
