"""Registration and session authentication routes."""

import sqlite3

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from models.user import authenticate, create, get_by_email
from utils.validation import clean_text, valid_email

bp = Blueprint("auth", __name__)


@bp.route("/register", methods=("GET", "POST"))
def register():
    if request.method == "POST":
        name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        try:
            name = clean_text(name, max_length=120)
            email = valid_email(email)
        except ValueError:
            email = ""
        if not name or not email or len(password) < 8 or len(password) > 128:
            flash("Enter a valid name, email, and password of at least 8 characters.", "error")
        elif get_by_email(email):
            flash("An account with that email already exists.", "error")
        else:
            try:
                create(name, email, password, "student")
            except sqlite3.IntegrityError:
                flash("An account with that email already exists.", "error")
            else:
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
