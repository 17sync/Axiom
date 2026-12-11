# Design documentation

## Object-oriented design in context

Axiom is primarily function-oriented rather than class-heavy. The actual application class supplied by the framework is Flask, and the project defines a small `Config` class in `config.py`. Domain behavior is organized into modules (`models.user`, `models.quiz`, `models.question`, and `models.attempt`) instead of artificial entity classes. This is an intentional simplicity choice for a small Flask/SQLite project.

The Mermaid class diagram labels these real Python modules as `<<module>>` artifacts rather than pretending they are unimplemented domain classes.

## Important responsibilities

| Module | Responsibility |
| --- | --- |
| `app.py` | Application factory, blueprint registration, context injection, CSRF hook, generic errors |
| `config.py` | Database path, secret/session settings, request size limit |
| `database/db.py` | Request-scoped SQLite connection, foreign keys, schema initialization command |
| `routes/common.py` | Login decorator, role decorator, CSRF token generation/validation |
| `models/user.py` | User lookup, password hashing/checking, account persistence |
| `models/question.py` | Teacher-owned question persistence |
| `models/quiz.py` | Quiz availability, question assignment, quiz persistence |
| `models/attempt.py` | Timed attempts, answer persistence, authoritative grading, result breakdown |
| `routes/*.py` | HTTP input, ownership checks, redirects, JSON responses, template selection |
| `utils/validation.py` | Shared text, email, integer, and datetime validation |

## Relationships

Routes depend on model functions. Models depend on `database.db.get_db()`. Templates depend on route-provided data and use `url_for` for endpoint links. `attempts` depend on quizzes and users; answers depend on attempts and questions. Teachers can only manipulate records owned by their user ID; students can only access their own attempts.

## Design principles and patterns actually used

- **Separation of concerns:** blueprints, model/data access, templates, static assets, and database helper have distinct roles.
- **Application factory:** `create_app` makes configuration and isolated test applications possible.
- **Blueprint modularity:** role/feature route groups are registered independently.
- **Request-scoped resource pattern:** Flask `g` stores one SQLite connection per request and teardown closes it.
- **Repository-like data-access modules:** model modules centralize SQL without introducing an ORM.
- **Defensive authorization:** authentication and ownership checks are performed on the server, not trusted to JavaScript.

## Refinement from design to implementation

The design began with three roles and six core data concepts. It was refined into normalized tables, route blueprints, model functions, shared validation, and templates. The examination sequence was refined further so the browser can autosave answers while the server controls the deadline and grading. Stage 3 then added CSRF, current-role checks, generic errors, and isolated tests without introducing a new framework.

