"""Administrator-only account and platform management."""

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from database.db import get_db
from models.user import create, get_by_id, list_all, update
from routes.common import roles_required

bp = Blueprint("admin", __name__, url_prefix="/admin")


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
            create(request.form["full_name"].strip(), request.form["email"].strip().lower(), request.form["password"], request.form["role"])
            flash("User created.", "success")
            return redirect(url_for("admin.dashboard"))
        except (KeyError, ValueError):
            flash("Please provide all required fields.", "error")
    return render_template("admin/user_form.html", user=None)


@bp.route("/users/<int:user_id>/edit", methods=("GET", "POST"))
@roles_required("admin")
def edit_user(user_id):
    user = get_by_id(user_id)
    if not user:
        abort(404)
    if request.method == "POST":
        update(user_id, request.form["full_name"].strip(), request.form["email"].strip().lower(), request.form["role"], request.form.get("is_active") == "1", request.form.get("password") or None)
        flash("User updated.", "success")
        return redirect(url_for("admin.dashboard"))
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
