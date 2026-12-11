"""Attempt creation, answer saving, and authoritative grading."""

from datetime import datetime, timedelta, timezone

from database.db import get_db


def _now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


def get(attempt_id):
    return get_db().execute("SELECT a.*, q.title, q.duration_minutes, q.total_marks FROM attempts a JOIN quizzes q ON q.id = a.quiz_id WHERE a.id = ?", (attempt_id,)).fetchone()


def create(quiz_id, student_id, duration_minutes):
    started = _now()
    deadline = started + timedelta(minutes=duration_minutes)
    db = get_db()
    cursor = db.execute("INSERT INTO attempts (quiz_id, student_id, started_at, deadline_at) VALUES (?, ?, ?, ?)", (quiz_id, student_id, started.isoformat(timespec="seconds"), deadline.isoformat(timespec="seconds")))
    db.commit()
    return get(cursor.lastrowid)


def for_student(student_id):
    return get_db().execute("SELECT a.*, q.title FROM attempts a JOIN quizzes q ON q.id = a.quiz_id WHERE a.student_id = ? ORDER BY a.started_at DESC", (student_id,)).fetchall()


def for_quiz(quiz_id):
    return get_db().execute("SELECT a.*, u.full_name, u.email FROM attempts a JOIN users u ON u.id = a.student_id WHERE a.quiz_id = ? ORDER BY a.started_at DESC", (quiz_id,)).fetchall()


def save_answer(attempt_id, question_id, selected_option):
    db = get_db()
    db.execute("INSERT INTO attempt_answers (attempt_id, question_id, selected_option) VALUES (?, ?, ?) ON CONFLICT(attempt_id, question_id) DO UPDATE SET selected_option = excluded.selected_option, answered_at = CURRENT_TIMESTAMP", (attempt_id, question_id, selected_option))
    db.commit()


def submit(attempt_id):
    db = get_db()
    attempt = get(attempt_id)
    if not attempt or attempt["status"] != "in_progress":
        return attempt
    questions = db.execute("SELECT qq.question_id, qq.marks, q.correct_option FROM quiz_questions qq JOIN questions q ON q.id = qq.question_id WHERE qq.quiz_id = ?", (attempt["quiz_id"],)).fetchall()
    answers = {row["question_id"]: row["selected_option"] for row in db.execute("SELECT question_id, selected_option FROM attempt_answers WHERE attempt_id = ?", (attempt_id,))}
    score = sum(row["marks"] for row in questions if answers.get(row["question_id"]) == row["correct_option"])
    total = sum(row["marks"] for row in questions)
    percentage = (score / total * 100) if total else 0
    status = "expired" if _now() >= datetime.fromisoformat(attempt["deadline_at"]) else "submitted"
    db.execute("UPDATE attempts SET status = ?, score = ?, percentage = ?, submitted_at = ? WHERE id = ? AND status = 'in_progress'", (status, score, percentage, _now().isoformat(timespec="seconds"), attempt_id))
    db.commit()
    return get(attempt_id)


def is_past_deadline(attempt):
    return _now() >= datetime.fromisoformat(attempt["deadline_at"])


def result_breakdown(attempt_id):
    """Return correct and incorrect answer counts after an attempt is graded."""
    db = get_db()
    row = db.execute("""SELECT
        SUM(CASE WHEN aa.selected_option = q.correct_option THEN 1 ELSE 0 END) AS correct,
        SUM(CASE WHEN aa.selected_option IS NOT NULL AND aa.selected_option != q.correct_option THEN 1 ELSE 0 END) AS incorrect,
        SUM(CASE WHEN aa.selected_option IS NULL THEN 1 ELSE 0 END) AS unanswered
        FROM attempts a JOIN quiz_questions qq ON qq.quiz_id = a.quiz_id
        JOIN questions q ON q.id = qq.question_id
        LEFT JOIN attempt_answers aa ON aa.attempt_id = a.id AND aa.question_id = q.id
        WHERE a.id = ?""", (attempt_id,)).fetchone()
    return {key: row[key] or 0 for key in ("correct", "incorrect", "unanswered")}
