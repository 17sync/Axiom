"""SQLite connection and schema helpers."""

import sqlite3
from pathlib import Path

from flask import current_app, g


def get_db():
    """Return the request-scoped SQLite connection."""
    if "db" not in g:
        database = Path(current_app.config["DATABASE"])
        database.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(database)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(_error=None):
    """Close the request-scoped connection, if one was opened."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create tables from schema.sql. This is called explicitly by a deployment."""
    db = get_db()
    schema = Path(current_app.root_path) / "database" / "schema.sql"
    db.executescript(schema.read_text(encoding="utf-8"))
    db.commit()


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(_init_db_command)


def _init_db_command():
    """CLI hook for an operator to initialize the database."""
    init_db()
    print("Initialized the database.")

