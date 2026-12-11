"""Timed examination, answer ownership, and grading coverage."""

from datetime import datetime, timedelta

from tests.test_base import AxiomTestCase


class ExaminationTests(AxiomTestCase):
    def setUp(self):
        super().setUp()
        self.teacher = self.seed_user("Teacher", "teacher@example.edu", "teacher")
        self.student = self.seed_user("Student", "student@example.edu", "student")
        with self.app.app_context():
            from database.db import get_db
            db = get_db()
            self.quiz_id = db.execute("INSERT INTO quizzes (teacher_id, title, duration_minutes, total_marks, is_published) VALUES (?, ?, ?, ?, 1)", (self.teacher["id"], "Available Quiz", 10, 2)).lastrowid
            self.question_id = db.execute("INSERT INTO questions (teacher_id, question_text, option_a, option_b, option_c, option_d, correct_option) VALUES (?, ?, ?, ?, ?, ?, ?)", (self.teacher["id"], "Capital of France?", "Berlin", "Paris", "Rome", "Oslo", "B")).lastrowid
            db.execute("INSERT INTO quiz_questions (quiz_id, question_id, marks) VALUES (?, ?, 2)", (self.quiz_id, self.question_id))
            db.commit()
        self.login("student@example.edu")

    def test_start_and_save_answer(self):
        response = self.post(f"/quiz/{self.quiz_id}/start")
        self.assertEqual(response.status_code, 302)
        with self.app.app_context():
            from database.db import get_db
            attempt_id = get_db().execute("SELECT id FROM attempts").fetchone()["id"]
        response = self.client.post(f"/quiz/attempts/{attempt_id}/answers", json={"question_id": self.question_id, "selected_option": "B"}, headers={"X-CSRFToken": self.csrf()})
        self.assertEqual(response.status_code, 200)

    def test_invalid_option_and_foreign_question_are_rejected(self):
        self.post(f"/quiz/{self.quiz_id}/start")
        with self.app.app_context():
            from database.db import get_db
            attempt_id = get_db().execute("SELECT id FROM attempts").fetchone()["id"]
        headers = {"X-CSRFToken": self.csrf()}
        self.assertEqual(self.client.post(f"/quiz/attempts/{attempt_id}/answers", json={"question_id": self.question_id, "selected_option": "Z"}, headers=headers).status_code, 400)
        self.assertEqual(self.client.post(f"/quiz/attempts/{attempt_id}/answers", json={"question_id": 999, "selected_option": "A"}, headers=headers).status_code, 400)

    def test_grading_and_duplicate_submission_protection(self):
        self.post(f"/quiz/{self.quiz_id}/start")
        with self.app.app_context():
            from database.db import get_db
            db = get_db()
            attempt_id = db.execute("SELECT id FROM attempts").fetchone()["id"]
        self.post(f"/quiz/attempts/{attempt_id}/answers", {"question_id": str(self.question_id), "selected_option": "B"})
        self.assertEqual(self.post(f"/quiz/attempts/{attempt_id}/submit").status_code, 302)
        self.assertEqual(self.post(f"/quiz/attempts/{attempt_id}/submit").status_code, 409)

    def test_deadline_expiration_submits_attempt(self):
        self.post(f"/quiz/{self.quiz_id}/start")
        with self.app.app_context():
            from database.db import get_db
            db = get_db()
            attempt_id = db.execute("SELECT id FROM attempts").fetchone()["id"]
            db.execute("UPDATE attempts SET deadline_at = ? WHERE id = ?", ((datetime.utcnow() - timedelta(minutes=1)).isoformat(), attempt_id))
            db.commit()
        response = self.client.get(f"/quiz/attempts/{attempt_id}")
        self.assertEqual(response.status_code, 302)
        with self.app.app_context():
            from database.db import get_db
            self.assertEqual(get_db().execute("SELECT status FROM attempts WHERE id = ?", (attempt_id,)).fetchone()["status"], "expired")

    def test_correct_answers_are_not_in_active_exam_html(self):
        self.post(f"/quiz/{self.quiz_id}/start")
        with self.app.app_context():
            from database.db import get_db
            attempt_id = get_db().execute("SELECT id FROM attempts").fetchone()["id"]
        response = self.client.get(f"/quiz/attempts/{attempt_id}")
        self.assertNotIn(b"correct_option", response.data)

    def test_unpublished_quiz_cannot_be_started(self):
        with self.app.app_context():
            from database.db import get_db
            get_db().execute("UPDATE quizzes SET is_published = 0 WHERE id = ?", (self.quiz_id,))
            get_db().commit()
        self.assertEqual(self.post(f"/quiz/{self.quiz_id}/start").status_code, 404)
