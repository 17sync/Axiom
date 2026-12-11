"""Quiz data access and availability queries."""

from datetime import datetime, timezone

from database.db import get_db


def get(quiz_id):
    return get_db().execute("SELECT q.*, u.full_name AS teacher_name FROM quizzes q JOIN users u ON u.id = q.teacher_id WHERE q.id = ?", (quiz_id,)).fetchone()


def list_all():
    return get_db().execute("SELECT q.*, u.full_name AS teacher_name FROM quizzes q JOIN users u ON u.id = q.teacher_id ORDER BY q.created_at DESC").fetchall()


def list_for_teacher(teacher_id):
    return get_db().execute("SELECT * FROM quizzes WHERE teacher_id = ? ORDER BY created_at DESC", (teacher_id,)).fetchall()


def list_questions(quiz_id, include_answers=False):
    columns = "q.*" if include_answers else "q.id, q.question_text, q.option_a, q.option_b, q.option_c, q.option_d"
    return get_db().execute(f"SELECT {columns}, qq.marks, qq.question_order FROM quiz_questions qq JOIN questions q ON q.id = qq.question_id WHERE qq.quiz_id = ? ORDER BY qq.question_order, q.id", (quiz_id,)).fetchall()


def is_available(quiz):
    if not quiz["is_published"]:
        return False
    now = datetime.now(timezone.utc).replace(tzinfo=None).isoformat(timespec="seconds")
    return (not quiz["available_from"] or quiz["available_from"] <= now) and (not quiz["available_until"] or quiz["available_until"] >= now)


def create(teacher_id, data):
    db = get_db()
    cursor = db.execute("INSERT INTO quizzes (teacher_id, title, description, duration_minutes, total_marks, available_from, available_until) VALUES (?, ?, ?, ?, ?, ?, ?)", (teacher_id, data["title"], data["description"], data["duration_minutes"], data["total_marks"], data.get("available_from") or None, data.get("available_until") or None))
    db.commit()
    return cursor.lastrowid


def get_owned(quiz_id, teacher_id):
    return get_db().execute("SELECT * FROM quizzes WHERE id = ? AND teacher_id = ?", (quiz_id, teacher_id)).fetchone()


def update(quiz_id, teacher_id, data):
    db = get_db()
    db.execute("UPDATE quizzes SET title = ?, description = ?, duration_minutes = ?, total_marks = ?, available_from = ?, available_until = ? WHERE id = ? AND teacher_id = ?", (data["title"], data["description"], data["duration_minutes"], data["total_marks"], data.get("available_from") or None, data.get("available_until") or None, quiz_id, teacher_id))
    db.commit()


def link_question(quiz_id, teacher_id, question_id, marks=1):
    db = get_db()
    owned = db.execute("SELECT 1 FROM quizzes WHERE id = ? AND teacher_id = ?", (quiz_id, teacher_id)).fetchone()
    question = db.execute("SELECT 1 FROM questions WHERE id = ? AND teacher_id = ?", (question_id, teacher_id)).fetchone()
    if not owned or not question:
        return False
    next_order = db.execute("SELECT COALESCE(MAX(question_order), -1) + 1 FROM quiz_questions WHERE quiz_id = ?", (quiz_id,)).fetchone()[0]
    db.execute("INSERT OR REPLACE INTO quiz_questions (quiz_id, question_id, marks, question_order) VALUES (?, ?, ?, ?)", (quiz_id, question_id, marks, next_order))
    db.execute("UPDATE quizzes SET total_marks = (SELECT COALESCE(SUM(marks), 0) FROM quiz_questions WHERE quiz_id = ?) WHERE id = ?", (quiz_id, quiz_id))
    db.commit()
    return True


def unlink_question(quiz_id, teacher_id, question_id):
    db = get_db()
    db.execute("DELETE FROM quiz_questions WHERE quiz_id = ? AND question_id = ? AND quiz_id IN (SELECT id FROM quizzes WHERE teacher_id = ?)", (quiz_id, question_id, teacher_id))
    db.execute("UPDATE quizzes SET total_marks = (SELECT COALESCE(SUM(marks), 0) FROM quiz_questions WHERE quiz_id = ?) WHERE id = ? AND teacher_id = ?", (quiz_id, quiz_id, teacher_id))
    db.commit()
