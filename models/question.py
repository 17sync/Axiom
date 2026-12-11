"""Question data access."""

from database.db import get_db


def list_for_teacher(teacher_id):
    return get_db().execute("SELECT * FROM questions WHERE teacher_id = ? ORDER BY id DESC", (teacher_id,)).fetchall()


def get_owned(question_id, teacher_id):
    return get_db().execute("SELECT * FROM questions WHERE id = ? AND teacher_id = ?", (question_id, teacher_id)).fetchone()


def create(teacher_id, data):
    db = get_db()
    cursor = db.execute(
        """INSERT INTO questions
        (teacher_id, question_text, option_a, option_b, option_c, option_d, correct_option)
        VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (teacher_id, data["question_text"], data["option_a"], data["option_b"], data["option_c"], data["option_d"], data["correct_option"]),
    )
    db.commit()
    return cursor.lastrowid


def update(question_id, teacher_id, data):
    db = get_db()
    db.execute(
        """UPDATE questions SET question_text = ?, option_a = ?, option_b = ?, option_c = ?, option_d = ?, correct_option = ?
        WHERE id = ? AND teacher_id = ?""",
        (data["question_text"], data["option_a"], data["option_b"], data["option_c"], data["option_d"], data["correct_option"], question_id, teacher_id),
    )
    db.commit()

