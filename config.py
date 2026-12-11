"""Application configuration for Axiom."""

from pathlib import Path
import os


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.environ.get("AXIOM_SECRET_KEY", "development-only-change-me")
    DATABASE = BASE_DIR / "instance" / "axiom.sqlite3"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("AXIOM_SECURE_COOKIES", "0") == "1"
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024
