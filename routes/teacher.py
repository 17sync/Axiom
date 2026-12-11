"""Teacher quiz and question management routes."""

from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for

from database.db import get_db
from models import question, quiz
from models.attempt import for_quiz, result_breakdown
from routes.common import roles_required
from utils.validation import clean_text, optional_datetime, positive_int

bp = Blueprint("teacher", __name__, url_prefix="/teacher")


def _question_data(form):
    values = {key: clean_text(form.get(key), max_length=1000) for key in ("question_text", "option_a", "option_b", "option_c", "option_d", "correct_option")}
    if values["correct_option"] not in "ABCD":
        raise ValueError("invalid question")
    return values


def _quiz_data(form, total_marks=0):
    """Normalize and validate the quiz form shared by create/edit."""
    title = clean_text(form.get("title"), max_length=160)
    description = clean_text(form.get("description"), required=False, max_length=2000)
    duration = positive_int(form.get("duration_minutes"), maximum=1440)
    start = optional_datetime(form.get("available_from"))
    end = optional_datetime(form.get("available_until"))
    if start and end and end < start:
        raise ValueError("Availability dates are out of order.")
    return {"title": title, "description": description, "duration_minutes": duration, "total_marks": total_marks, "available_from": start, "available_until": end}


@bp.get("/")
@roles_required("teacher")
def dashboard():
    db = get_db()
    teacher_id = session["user_id"]
    stats = {
        "quizzes": db.execute("SELECT COUNT(*) FROM quizzes WHERE teacher_id = ?", (teacher_id,)).fetchone()[0],
        "published": db.execute("SELECT COUNT(*) FROM quizzes WHERE teacher_id = ? AND is_published = 1", (teacher_id,)).fetchone()[0],
        "attempts": db.execute("SELECT COUNT(*) FROM attempts a JOIN quizzes q ON q.id = a.quiz_id WHERE q.teacher_id = ?", (teacher_id,)).fetchone()[0],
        "average": db.execute("SELECT COALESCE(AVG(a.percentage), 0) FROM attempts a JOIN quizzes q ON q.id = a.quiz_id WHERE q.teacher_id = ? AND a.status != 'in_progress'", (teacher_id,)).fetchone()[0],
    }
    return render_template("teacher/dashboard.html", stats=stats, quizzes=quiz.list_for_teacher(teacher_id), questions=question.list_for_teacher(teacher_id))


@bp.route("/questions/new", methods=("GET", "POST"))
@roles_required("teacher")
def create_question():
    if request.method == "POST":
        try:
            question.create(session["user_id"], _question_data(request.form))
            flash("Question created.", "success")
            return redirect(url_for("teacher.dashboard"))
        except ValueError:
            flash("All question fields are required.", "error")
    return render_template("teacher/question_form.html", item=None)


@bp.route("/questions/<int:question_id>/edit", methods=("GET", "POST"))
@roles_required("teacher")
def edit_question(question_id):
    item = question.get_owned(question_id, session["user_id"])
    if not item:
        abort(404)
    if request.method == "POST":
        try:
            question.update(question_id, session["user_id"], _question_data(request.form))
            return redirect(url_for("teacher.dashboard"))
        except ValueError:
            flash("All question fields are required.", "error")
    return render_template("teacher/question_form.html", item=item)


@bp.post("/questions/<int:question_id>/delete")
@roles_required("teacher")
def delete_question(question_id):
    get_db().execute("DELETE FROM questions WHERE id = ? AND teacher_id = ?", (question_id, session["user_id"]))
    get_db().commit()
    return redirect(url_for("teacher.dashboard"))


@bp.route("/quizzes/new", methods=("GET", "POST"))
@roles_required("teacher")
def create_quiz():
    if request.method == "POST":
        try:
            marks = int(request.form.get("total_marks", 0))
            if marks < 0:
                raise ValueError
            quiz.create(session["user_id"], _quiz_data(request.form, marks))
            flash("Quiz created. Add questions from the quiz editor.", "success")
            return redirect(url_for("teacher.dashboard"))
        except (KeyError, ValueError):
            flash("Provide a valid title, duration, and marks.", "error")
    return render_template("teacher/quiz_form.html")


@bp.post("/quizzes/<int:quiz_id>/publish")
@roles_required("teacher")
def publish_quiz(quiz_id):
    get_db().execute("UPDATE quizzes SET is_published = CASE is_published WHEN 1 THEN 0 ELSE 1 END WHERE id = ? AND teacher_id = ?", (quiz_id, session["user_id"]))
    get_db().commit()
    return redirect(url_for("teacher.dashboard"))


@bp.route("/quizzes/<int:quiz_id>/edit", methods=("GET", "POST"))
@roles_required("teacher")
def edit_quiz(quiz_id):
    item = quiz.get_owned(quiz_id, session["user_id"])
    if not item:
        abort(404)
    if request.method == "POST":
        try:
            quiz.update(quiz_id, session["user_id"], _quiz_data(request.form, item["total_marks"]))
            return redirect(url_for("teacher.dashboard"))
        except (KeyError, ValueError):
            flash("Provide a valid title and duration.", "error")
    return render_template("teacher/quiz_form.html", item=item)


@bp.post("/quizzes/<int:quiz_id>/questions")
@roles_required("teacher")
def add_question(quiz_id):
    try:
        question_id = int(request.form["question_id"])
        marks = int(request.form.get("marks", 1))
        if marks < 1 or not quiz.link_question(quiz_id, session["user_id"], question_id, marks):
            raise ValueError
    except (KeyError, ValueError):
        flash("Invalid question or marks.", "error")
    return redirect(url_for("teacher.dashboard"))


@bp.post("/quizzes/<int:quiz_id>/questions/<int:question_id>/remove")
@roles_required("teacher")
def remove_question(quiz_id, question_id):
    quiz.unlink_question(quiz_id, session["user_id"], question_id)
    return redirect(url_for("teacher.dashboard"))


@bp.get("/quizzes/<int:quiz_id>/attempts")
@roles_required("teacher")
def attempts(quiz_id):
    item = quiz.get(quiz_id)
    if not item or item["teacher_id"] != session["user_id"]:
        abort(404)
    return render_template("teacher/attempts.html", quiz=item, attempts=for_quiz(quiz_id))


@bp.get("/attempts/<int:attempt_id>")
@roles_required("teacher")
def attempt_detail(attempt_id):
    row = get_db().execute("SELECT a.*, q.title, q.total_marks, u.full_name, u.email FROM attempts a JOIN quizzes q ON q.id = a.quiz_id JOIN users u ON u.id = a.student_id WHERE a.id = ? AND q.teacher_id = ?", (attempt_id, session["user_id"])).fetchone()
    if not row:
        abort(404)
    return render_template("teacher/attempt_detail.html", attempt=row, breakdown=result_breakdown(attempt_id))
