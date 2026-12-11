"""Student dashboard and attempt routes."""

from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for

from models import attempt, quiz
from routes.common import roles_required

bp = Blueprint("student", __name__, url_prefix="/student")


@bp.get("/")
@roles_required("student")
def dashboard():
    return render_template("student/dashboard.html", quizzes=quiz.list_all(), attempts=attempt.for_student(session["user_id"]))


@bp.get("/attempts/<int:attempt_id>")
@roles_required("student")
def result(attempt_id):
    item = attempt.get(attempt_id)
    if not item or item["student_id"] != session["user_id"]:
        abort(404)
    return render_template("student/result.html", attempt=item)

