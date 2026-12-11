"""Student dashboard and attempt routes."""

from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for

from models import attempt, quiz
from routes.common import roles_required

bp = Blueprint("student", __name__, url_prefix="/student")


@bp.get("/")
@roles_required("student")
def dashboard():
    all_quizzes = quiz.list_all()
    available = [item for item in all_quizzes if quiz.is_available(item)]
    upcoming = [item for item in all_quizzes if item["is_published"] and item not in available]
    history = attempt.for_student(session["user_id"])
    return render_template("student/dashboard.html", available=available, upcoming=upcoming, attempts=history, recent_attempts=history[:3])


@bp.get("/attempts/<int:attempt_id>")
@roles_required("student")
def result(attempt_id):
    item = attempt.get(attempt_id)
    if not item or item["student_id"] != session["user_id"]:
        abort(404)
    return render_template("student/result.html", attempt=item, breakdown=attempt.result_breakdown(attempt_id))
