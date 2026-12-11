"""Role and ownership authorization coverage."""

from tests.test_base import AxiomTestCase


class AuthorizationTests(AxiomTestCase):
    def test_student_cannot_access_teacher_or_admin(self):
        self.seed_user("Student", "student@example.edu", "student")
        self.login("student@example.edu")
        self.assertEqual(self.client.get("/teacher/").status_code, 403)
        self.assertEqual(self.client.get("/admin/").status_code, 403)

    def test_teacher_cannot_access_admin(self):
        self.seed_user("Teacher", "teacher@example.edu", "teacher")
        self.login("teacher@example.edu")
        self.assertEqual(self.client.get("/admin/").status_code, 403)

    def test_student_cannot_view_another_students_attempt(self):
        student = self.seed_user("Student", "student@example.edu", "student")
        other = self.seed_user("Other", "other@example.edu", "student")
        with self.app.app_context():
            from database.db import get_db
            quiz_id = get_db().execute("INSERT INTO quizzes (teacher_id, title, duration_minutes, total_marks) VALUES (?, ?, ?, ?)", (1, "Quiz", 10, 1)).lastrowid
            get_db().commit()
            attempt_id = get_db().execute("INSERT INTO attempts (quiz_id, student_id, started_at, deadline_at) VALUES (?, ?, datetime('now'), datetime('now', '+10 minutes'))", (quiz_id, other["id"])).lastrowid
            get_db().commit()
        self.login("student@example.edu")
        self.assertEqual(self.client.get(f"/student/attempts/{attempt_id}").status_code, 404)

