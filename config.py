"""Application configuration for Axiom."""

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = "change-this-development-secret"
    DATABASE = BASE_DIR / "instance" / "axiom.sqlite3"
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = False
    MAX_CONTENT_LENGTH = 2 * 1024 * 1024

