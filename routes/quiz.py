"""Secure examination lifecycle routes."""

from flask import Blueprint, abort, jsonify, redirect, render_template, request, session, url_for

from database.db import get_db
from models import attempt, quiz
from routes.common import roles_required

bp = Blueprint("quiz", __name__, url_prefix="/quiz")


@bp.post("/<int:quiz_id>/start")
@roles_required("student")
def start(quiz_id):
    item = quiz.get(quiz_id)
    if not item or not quiz.is_available(item):
        abort(404)
    current = get_db().execute("SELECT * FROM attempts WHERE quiz_id = ? AND student_id = ? AND status = 'in_progress' ORDER BY id DESC LIMIT 1", (quiz_id, session["user_id"])).fetchone()
    if current:
        return redirect(url_for("quiz.take", attempt_id=current["id"]))
    new_attempt = attempt.create(quiz_id, session["user_id"], item["duration_minutes"])
    return redirect(url_for("quiz.take", attempt_id=new_attempt["id"]))


@bp.get("/attempts/<int:attempt_id>")
@roles_required("student")
def take(attempt_id):
    item = attempt.get(attempt_id)
    if not item or item["student_id"] != session["user_id"]:
        abort(404)
    if item["status"] == "in_progress" and attempt.is_past_deadline(item):
        item = attempt.submit(attempt_id)
    if item["status"] != "in_progress":
        return redirect(url_for("student.result", attempt_id=attempt_id))
    return render_template("student/exam.html", attempt=item, questions=quiz.list_questions(item["quiz_id"]))


@bp.post("/attempts/<int:attempt_id>/answers")
@roles_required("student")
def save_answer(attempt_id):
    item = attempt.get(attempt_id)
    if not item or item["student_id"] != session["user_id"] or item["status"] != "in_progress":
        return jsonify(error="Attempt is not available."), 403
    if attempt.is_past_deadline(item):
        attempt.submit(attempt_id)
        return jsonify(error="The deadline has passed."), 409
    data = request.get_json(silent=True) or request.form
    selected = data.get("selected_option")
    question_id = data.get("question_id")
    if selected not in {"A", "B", "C", "D"} or not question_id:
        return jsonify(error="Invalid answer."), 400
    try:
        question_id = int(question_id)
    except (TypeError, ValueError):
        return jsonify(error="Invalid question."), 400
    allowed = get_db().execute("SELECT 1 FROM quiz_questions WHERE quiz_id = ? AND question_id = ?", (item["quiz_id"], question_id)).fetchone()
    if not allowed:
        return jsonify(error="Invalid question."), 400
    attempt.save_answer(attempt_id, question_id, selected)
    return jsonify(saved=True)


@bp.post("/attempts/<int:attempt_id>/submit")
@roles_required("student")
def submit(attempt_id):
    item = attempt.get(attempt_id)
    if not item or item["student_id"] != session["user_id"]:
        abort(404)
    if item["status"] != "in_progress":
        return jsonify(error="This attempt has already been submitted."), 409
    attempt.submit(attempt_id)
    return redirect(url_for("student.result", attempt_id=attempt_id))
