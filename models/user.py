"""User data access and password helpers."""

from werkzeug.security import check_password_hash, generate_password_hash

from database.db import get_db


def get_by_id(user_id):
    return get_db().execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()


def get_by_email(email):
    return get_db().execute("SELECT * FROM users WHERE email = ? COLLATE NOCASE", (email,)).fetchone()


def list_all():
    return get_db().execute("SELECT * FROM users ORDER BY created_at DESC, id DESC").fetchall()


def create(full_name, email, password, role="student"):
    db = get_db()
    cursor = db.execute(
        "INSERT INTO users (full_name, email, password_hash, role) VALUES (?, ?, ?, ?)",
        (full_name, email, generate_password_hash(password), role),
    )
    db.commit()
    return get_by_id(cursor.lastrowid)


def update(user_id, full_name, email, role, is_active, password=None):
    db = get_db()
    if password:
        db.execute(
            "UPDATE users SET full_name = ?, email = ?, role = ?, is_active = ?, password_hash = ? WHERE id = ?",
            (full_name, email, role, int(is_active), generate_password_hash(password), user_id),
        )
    else:
        db.execute(
            "UPDATE users SET full_name = ?, email = ?, role = ?, is_active = ? WHERE id = ?",
            (full_name, email, role, int(is_active), user_id),
        )
    db.commit()


def authenticate(email, password):
    user = get_by_email(email)
    if user and user["is_active"] and check_password_hash(user["password_hash"], password):
        return user
    return None

