"""Administrator-only account and platform management."""

import sqlite3

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from database.db import get_db
from models.user import create, get_by_id, list_all, update
from routes.common import roles_required
from utils.validation import clean_text, valid_email

bp = Blueprint("admin", __name__, url_prefix="/admin")


def _user_data(form, *, require_password):
    """Validate the controlled administrator account form."""
    name = clean_text(form.get("full_name"), max_length=120)
    email = valid_email(form.get("email"))
    role = form.get("role", "")
    if role not in {"student", "teacher", "admin"}:
        raise ValueError("Invalid role.")
    password = form.get("password", "")
    if require_password and not password:
        raise ValueError("Password is required.")
    if password and not 8 <= len(password) <= 128:
        raise ValueError("Password length is invalid.")
    return name, email, role, password or None


@bp.get("/")
@roles_required("admin")
def dashboard():
    db = get_db()
    stats = {
        "users": db.execute("SELECT COUNT(*) FROM users").fetchone()[0],
        "students": db.execute("SELECT COUNT(*) FROM users WHERE role = 'student'").fetchone()[0],
        "teachers": db.execute("SELECT COUNT(*) FROM users WHERE role = 'teacher'").fetchone()[0],
        "quizzes": db.execute("SELECT COUNT(*) FROM quizzes").fetchone()[0],
    }
    recent_users = db.execute("SELECT * FROM users ORDER BY created_at DESC, id DESC LIMIT 5").fetchall()
    return render_template("admin/dashboard.html", stats=stats, users=list_all(), recent_users=recent_users)


@bp.route("/users/new", methods=("GET", "POST"))
@roles_required("admin")
def create_user():
    if request.method == "POST":
        try:
            name, email, role, password = _user_data(request.form, require_password=True)
            create(name, email, password, role)
            flash("User created.", "success")
            return redirect(url_for("admin.dashboard"))
        except (KeyError, ValueError, sqlite3.IntegrityError):
            flash("Please provide all required fields.", "error")
    return render_template("admin/user_form.html", user=None)


@bp.route("/users/<int:user_id>/edit", methods=("GET", "POST"))
@roles_required("admin")
def edit_user(user_id):
    user = get_by_id(user_id)
    if not user:
        abort(404)
    if request.method == "POST":
        try:
            name, email, role, password = _user_data(request.form, require_password=False)
            update(user_id, name, email, role, request.form.get("is_active") == "1", password)
            flash("User updated.", "success")
            return redirect(url_for("admin.dashboard"))
        except (KeyError, ValueError, sqlite3.IntegrityError):
            flash("Please provide valid, unique account details.", "error")
    return render_template("admin/user_form.html", user=user)


@bp.post("/users/<int:user_id>/delete")
@roles_required("admin")
def delete_user(user_id):
    get_db().execute("DELETE FROM users WHERE id = ?", (user_id,))
    get_db().commit()
    flash("User deleted.", "success")
    return redirect(url_for("admin.dashboard"))


@bp.get("/quizzes")
@roles_required("admin")
def quizzes():
    rows = get_db().execute("SELECT q.*, u.full_name AS teacher_name FROM quizzes q JOIN users u ON u.id = q.teacher_id ORDER BY q.created_at DESC").fetchall()
    return render_template("admin/quizzes.html", quizzes=rows)
