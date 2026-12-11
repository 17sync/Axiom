# Architecture document pointer

The canonical Stage 4 architecture evaluation is [docs/architecture.md](architecture.md). It compares the selected Flask blueprint modular monolith with a separate API/frontend candidate and records the maintainability, simplicity, scalability, security, and testability decision.

The implementation-specific security notes remain here for compatibility with earlier project stages: `app.py` registers blueprints, `database/db.py` owns request-scoped SQLite connections, the server records attempt start/deadline values, correct answers are not sent to active students, POST requests use CSRF tokens, and role checks reload the active database user.
