# Axiom architecture

`app.py` creates the Flask application and registers blueprints. Route modules handle HTTP concerns and call model functions. `database/db.py` owns request-scoped SQLite connections. `schema.sql` is the single source of truth for tables, constraints, foreign keys, and indexes.

The examination server records `started_at` and `deadline_at`, checks ownership and deadline on every answer/submit request, and calculates marks from the stored correct option only during submission. Templates never receive correct options for an active exam.

Initialize the database only as an explicit deployment step with the Flask CLI; it is intentionally not run as part of this project setup.

