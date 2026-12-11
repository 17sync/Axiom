"""Teacher quiz and question-management coverage."""

from tests.test_base import AxiomTestCase


class QuizTests(AxiomTestCase):
    def setUp(self):
        super().setUp()
        self.seed_user("Teacher", "teacher@example.edu", "teacher")
        self.login("teacher@example.edu")

    def test_create_edit_and_publish_quiz(self):
        response = self.post("/teacher/quizzes/new", {"title": "Midterm", "description": "Core topics", "duration_minutes": "30", "total_marks": "0"})
        self.assertEqual(response.status_code, 302)
        with self.app.app_context():
            from database.db import get_db
            quiz_id = get_db().execute("SELECT id FROM quizzes WHERE title = 'Midterm'").fetchone()["id"]
        response = self.post(f"/teacher/quizzes/{quiz_id}/edit", {"title": "Updated Midterm", "duration_minutes": "45"})
        self.assertEqual(response.status_code, 302)
        response = self.post(f"/teacher/quizzes/{quiz_id}/publish")
        self.assertEqual(response.status_code, 302)

    def test_question_creation_and_invalid_question_rejection(self):
        response = self.post("/teacher/questions/new", {"question_text": "2 + 2?", "option_a": "3", "option_b": "4", "option_c": "5", "option_d": "6", "correct_option": "B"})
        self.assertEqual(response.status_code, 302)
        response = self.post("/teacher/questions/new", {"question_text": "Missing option", "correct_option": "Z"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"required", response.data)

    def test_invalid_quiz_data_is_rejected(self):
        response = self.post("/teacher/quizzes/new", {"title": "", "duration_minutes": "-1", "total_marks": "0"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"valid title", response.data)

    def test_malformed_id_returns_not_found(self):
        self.assertEqual(self.client.get("/teacher/quizzes/999/attempts").status_code, 404)

