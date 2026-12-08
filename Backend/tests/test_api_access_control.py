"""Role-based API access-control regression tests.

Uses an isolated in-memory SQLite database and dependency overrides. It does
not start application lifespan, connect to Neo4j, or load ML artifacts.
Run from Backend/: python -m unittest tests.test_api_access_control -v
"""
import unittest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Alert, Base, User, get_db
from app.main import app, get_current_user


class TestApiAccessControl(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
        self.Session = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        Base.metadata.create_all(bind=self.engine)
        self.user = User(
            id="access-test-user",
            email="access@example.test",
            hashed_password="not-used",
            role="analyst",
            is_active=True,
        )

        def override_get_db():
            db = self.Session()
            try:
                yield db
            finally:
                db.close()

        app.dependency_overrides[get_db] = override_get_db
        app.dependency_overrides[get_current_user] = lambda: self.user
        self.client = TestClient(app)

        with self.Session() as db:
            db.add(Alert(
                id="access-test-alert",
                transaction_id="access-test-transaction",
                risk_level="high",
                violation_type="test_violation",
                regulation_cited="test source",
                status="open",
            ))
            db.commit()

    def tearDown(self):
        app.dependency_overrides.clear()
        Base.metadata.drop_all(bind=self.engine)
        self.engine.dispose()

    def set_role(self, role):
        self.user.role = role

    def test_analyst_cannot_access_admin_user_or_audit_routes(self):
        self.set_role("analyst")
        self.assertEqual(self.client.get("/users").status_code, 403)
        self.assertEqual(self.client.get("/audit-logs").status_code, 403)

    def test_officer_cannot_access_admin_routes(self):
        self.set_role("officer")
        self.assertEqual(self.client.get("/users").status_code, 403)
        self.assertEqual(self.client.get("/audit-logs").status_code, 403)

    def test_analyst_cannot_resolve_or_escalate_alerts(self):
        self.set_role("analyst")
        resolve = self.client.put(
            "/alerts/access-test-alert/resolve", json={"notes": "not permitted"}
        )
        escalate = self.client.put("/alerts/access-test-alert/escalate")
        self.assertEqual(resolve.status_code, 403)
        self.assertEqual(escalate.status_code, 403)
        with self.Session() as db:
            alert = db.query(Alert).filter_by(id="access-test-alert").one()
            self.assertEqual(alert.status, "open")

    def test_officer_can_resolve_and_escalate_alerts(self):
        self.set_role("officer")
        resolved = self.client.put(
            "/alerts/access-test-alert/resolve", json={"notes": "review completed"}
        )
        self.assertEqual(resolved.status_code, 200)

        with self.Session() as db:
            alert = db.query(Alert).filter_by(id="access-test-alert").one()
            alert.status = "open"
            db.commit()

        escalated = self.client.put("/alerts/access-test-alert/escalate")
        self.assertEqual(escalated.status_code, 200)

    def test_alert_query_parameters_are_bounded(self):
        self.set_role("analyst")
        self.assertEqual(self.client.get("/alerts?limit=0").status_code, 422)
        self.assertEqual(self.client.get("/alerts?limit=101").status_code, 422)
        self.assertEqual(self.client.get("/alerts?offset=-1").status_code, 422)
        self.assertEqual(self.client.get("/alerts?status=unknown").status_code, 422)
        self.assertEqual(self.client.get("/alerts?risk_level=critical").status_code, 422)

    def test_audit_log_limit_is_bounded(self):
        self.set_role("admin")
        self.assertEqual(self.client.get("/audit-logs?limit=0").status_code, 422)
        self.assertEqual(self.client.get("/audit-logs?limit=501").status_code, 422)

    def test_admin_can_read_user_and_audit_routes(self):
        self.set_role("admin")
        self.assertEqual(self.client.get("/users").status_code, 200)
        self.assertEqual(self.client.get("/audit-logs").status_code, 200)


if __name__ == "__main__":
    unittest.main()
