"""Authentication and protected-route coverage."""

from tests.test_base import AxiomTestCase
from database.db import get_db


class AuthenticationTests(AxiomTestCase):
    def test_successful_registration_creates_student(self):
        response = self.post("/register", {"full_name": "New Student", "email": "student@example.edu", "password": "password123"})
        self.assertEqual(response.status_code, 302)
        with self.app.app_context():
            row = get_db().execute("SELECT role FROM users WHERE email = ?", ("student@example.edu",)).fetchone()
            self.assertEqual(row["role"], "student")

    def test_duplicate_email_is_rejected(self):
        self.seed_user("Existing", "existing@example.edu", "student")
        response = self.post("/register", {"full_name": "Other", "email": "EXISTING@example.edu", "password": "password123"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"already exists", response.data)

    def test_login_and_logout(self):
        self.seed_user("Student", "student@example.edu", "student")
        response = self.login("student@example.edu")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.client.get("/logout").status_code, 302)
        self.assertEqual(self.client.get("/student/").status_code, 302)

    def test_incorrect_password_is_rejected(self):
        self.seed_user("Student", "student@example.edu", "student")
        response = self.login("student@example.edu", "wrong-password")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Invalid email or password", response.data)

    def test_protected_route_redirects_anonymous_user(self):
        response = self.client.get("/student/")
        self.assertEqual(response.status_code, 302)
        self.assertIn(b"/login", response.data)

    def test_state_changing_request_without_csrf_is_rejected(self):
        response = self.client.post("/login", data={"email": "student@example.edu", "password": "password123"})
        self.assertEqual(response.status_code, 400)
