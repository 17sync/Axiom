"""Axiom Online Examination and Quiz Portal application."""

from flask import Flask, abort, render_template, request, session

from config import Config
from database.db import init_app
from models.user import get_by_id
from routes import admin, auth, quiz, student, teacher
from routes.common import csrf_token, validate_csrf


def create_app(config_class=Config):
    """Create and configure the Flask application."""
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(teacher.bp)
    app.register_blueprint(student.bp)
    app.register_blueprint(quiz.bp)

    @app.context_processor
    def inject_current_user():
        user = get_by_id(session["user_id"]) if session.get("user_id") else None
        return {"current_user": user, "csrf_token": csrf_token}

    @app.before_request
    def protect_state_changes():
        if request.method == "POST":
            provided = request.form.get("csrf_token") or request.headers.get("X-CSRFToken")
            if not validate_csrf(provided):
                abort(400, description="Invalid request token.")

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.errorhandler(403)
    def forbidden(_error):
        return render_template("error.html", code=403, message="You are not authorized to access this page."), 403

    @app.errorhandler(404)
    def not_found(_error):
        return render_template("error.html", code=404, message="The requested page was not found."), 404

    @app.errorhandler(400)
    def bad_request(_error):
        return render_template("error.html", code=400, message="The request could not be processed."), 400

    @app.errorhandler(500)
    def internal_error(_error):
        return render_template("error.html", code=500, message="Axiom could not complete that request."), 500

    return app


app = create_app()
