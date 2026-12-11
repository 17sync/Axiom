"""Registration and session authentication routes."""

import re

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from models.user import authenticate, create, get_by_email

bp = Blueprint("auth", __name__)


@bp.route("/register", methods=("GET", "POST"))
def register():
    if request.method == "POST":
        name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email) or len(password) < 8:
            flash("Enter a valid name, email, and password of at least 8 characters.", "error")
        elif get_by_email(email):
            flash("An account with that email already exists.", "error")
        else:
            create(name, email, password, "student")
            flash("Registration complete. Please log in.", "success")
            return redirect(url_for("auth.login"))
    return render_template("auth/register.html")


@bp.route("/login", methods=("GET", "POST"))
def login():
    if request.method == "POST":
        user = authenticate(request.form.get("email", "").strip(), request.form.get("password", ""))
        if user is None:
            flash("Invalid email or password.", "error")
        else:
            session.clear()
            session["user_id"] = user["id"]
            session["role"] = user["role"]
            return redirect(url_for(f"{user['role']}.dashboard"))
    return render_template("auth/login.html")


@bp.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))

