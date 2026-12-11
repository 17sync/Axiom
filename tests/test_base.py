"""Shared temporary-database test helpers. Tests are not run during setup."""

import tempfile
import unittest
from pathlib import Path

from app import create_app
from database.db import get_db, init_db
from models.user import create


class TestConfig:
    TESTING = True
    SECRET_KEY = "test-secret"
    SESSION_COOKIE_SECURE = False
    DATABASE = None


class AxiomTestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        TestConfig.DATABASE = Path(self.temp_dir.name) / "test.sqlite3"
        self.app = create_app(TestConfig)
        self.client = self.app.test_client()
        with self.app.app_context():
            init_db()

    def tearDown(self):
        self.temp_dir.cleanup()

    def csrf(self):
        self.client.get("/login")
        with self.client.session_transaction() as session:
            return session["csrf_token"]

    def post(self, path, data=None, **kwargs):
        data = dict(data or {})
        data.setdefault("csrf_token", self.csrf())
        return self.client.post(path, data=data, **kwargs)

    def seed_user(self, name, email, role, password="password123"):
        with self.app.app_context():
            return create(name, email, password, role)

    def login(self, email, password="password123"):
        return self.post("/login", {"email": email, "password": password})

