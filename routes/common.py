"""Shared authentication and authorization decorators."""

from functools import wraps
import hashlib
import hmac
import secrets

from flask import abort, g, redirect, session, url_for

from models.user import get_by_id


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        user_id = session.get("user_id")
        user = get_by_id(user_id) if user_id else None
        if user is None or not user["is_active"]:
            session.clear()
            return redirect(url_for("auth.login"))
        g.current_user = user
        return view(*args, **kwargs)
    return wrapped


def roles_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if g.current_user["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)
        return wrapped
    return decorator


def csrf_token():
    """Return a per-session CSRF token for HTML forms and AJAX requests."""
    token = session.get("csrf_token")
    if not token:
        token = secrets.token_urlsafe(32)
        session["csrf_token"] = token
    return token


def validate_csrf(provided):
    """Validate a submitted token without leaking comparison details."""
    expected = session.get("csrf_token", "")
    return bool(provided) and bool(expected) and hmac.compare_digest(
        hashlib.sha256(provided.encode()).digest(), hashlib.sha256(expected.encode()).digest()
    )
