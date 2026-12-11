# Axiom — Online Examination and Quiz Portal

Axiom is a Python and Flask web application for creating, delivering, and assessing university quizzes and examinations. It gives administrators control over accounts, teachers tools for building assessments, and students a secure workspace for timed attempts and results.

> **Project status:** Semester-project source and documentation. The application, tests, and deployment instructions are present, but tests and deployment have not been executed in the restricted development environment.

## Project overview

Traditional examination workflows often split question authoring, delivery, timing, marking, and results across disconnected tools. Axiom brings those activities into one small, understandable portal. The server remains authoritative for identity, permissions, deadlines, answer validation, and grading.

## Problem statement

Universities need a lightweight examination platform that can be understood and maintained by a student development team without introducing a large frontend framework or database server. The system must support different university roles while protecting exam attempts and producing consistent results.

## Objectives

- Provide secure registration and session-based login for students.
- Give administrators account, role, activation, and platform oversight tools.
- Let teachers create MCQ questions, assemble quizzes, schedule availability, and review attempts.
- Let students discover eligible examinations, complete timed attempts, save answers, and view results.
- Keep the stack minimal: Flask, SQLite, HTML, CSS, and vanilla JavaScript.
- Demonstrate modular design, database normalization, validation, security review, and automated test preparation.

## Main features

| Area | Features |
| --- | --- |
| Authentication | Student registration, hashed passwords, login, logout, active-account checks, CSRF tokens |
| Administration | User statistics, registration list, user creation/editing/deletion, role assignment, activation state, quiz overview |
| Teaching | Quiz creation/editing, MCQ question bank, four options, correct answer selection, question marks, publish/unpublish, attempt reports |
| Examination | Availability checks, server-created deadlines, answer autosave, question navigation, timeout handling, automatic submission and grading |
| Results | Score, percentage, correct/incorrect/unanswered counts, attempt history, teacher result detail |
| Quality | Parameterized SQL, foreign keys, input validation, generic error pages, unittest suite using temporary databases |

## User roles and permissions

| Role | Permissions |
| --- | --- |
| Administrator | View platform statistics and users; create, edit, delete, activate/deactivate, and assign roles; view all quizzes |
| Teacher | Manage owned questions and quizzes; assign question marks; publish/unpublish owned quizzes; view owned quiz attempts and student results |
| Student | Register and log in; view available/upcoming examinations; start owned attempts; save MCQ answers; submit once; view personal results and history |

All protected routes reload the active user from the database. Attempt and quiz ownership is checked server-side.

## Technology stack

- Python 3
- Flask 3.x (the only external Python dependency)
- SQLite through Python’s built-in `sqlite3` module
- Jinja2 templates through Flask
- HTML5, CSS3, and vanilla JavaScript
- Python `unittest` and Flask’s test client for the written test suite

No React, Node.js, Docker, PostgreSQL, SQLAlchemy, or frontend build tool is used.

## System architecture

The application uses a small Flask application factory with route blueprints, function-oriented model/data-access modules, a request-scoped SQLite connection, server-rendered Jinja templates, and static CSS/JavaScript. See [docs/architecture.md](docs/architecture.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), and the diagrams in [diagrams/](diagrams/).

```text
Browser
  ↓ HTTP / HTML forms / JSON autosave
Flask app factory (app.py)
  ├── Auth, admin, teacher, student, quiz blueprints
  ├── Common login, role, and CSRF helpers
  ├── Model/data-access modules
  └── Request-scoped sqlite3 connection
        ↓
      SQLite schema (database/schema.sql)
```

## Directory structure

```text
Axiom/
├── app.py                    # Flask application factory and error handlers
├── config.py                 # Application and session configuration
├── requirements.txt          # Flask dependency declaration
├── database/
│   ├── db.py                 # SQLite connection and init command
│   └── schema.sql             # Tables, constraints, foreign keys, indexes
├── models/                   # Function-oriented data access and grading logic
├── routes/                   # Auth, admin, teacher, student, and quiz blueprints
├── templates/                # Shared, role, auth, exam, and result views
├── static/                   # CSS and examination JavaScript
├── utils/                    # Reusable validation helpers
├── tests/                    # unittest suite; intentionally not executed here
├── docs/                     # Project, process, design, deployment, and QA docs
├── diagrams/                 # Mermaid UML, sequence, activity, ER, architecture
├── reviews/                  # Honest review templates and checklist
├── instance/                 # Runtime SQLite location; generated DB ignored
└── README.txt                # Submission-friendly plain-text summary
```

## Database design overview

The normalized schema contains:

- `users`: identity, role, password hash, activation state.
- `questions`: teacher-owned MCQs and their four options/correct option.
- `quizzes`: teacher-owned metadata, duration, marks, availability, publication state.
- `quiz_questions`: many-to-many quiz/question relationship with marks and order.
- `attempts`: student/quiz attempt timing, status, score, and percentage.
- `attempt_answers`: one selected option per attempt/question.

Foreign keys use cascade behavior where child records cannot exist meaningfully without their parent. Check constraints restrict roles, statuses, option values, and positive durations/marks. The full design is in [docs/database-design.md](docs/database-design.md).

## Screenshots

Screenshots have not been captured yet. Add project screenshots later without committing private account data:

```text
docs/screenshots/
├── landing-page.png
├── student-dashboard.png
├── teacher-dashboard.png
├── admin-dashboard.png
└── examination-page.png
```

## Partner setup

The following are instructions for the partner to perform later. They were not executed while preparing this repository.

### 1. Clone and enter the repository

```bash
git clone https://github.com/17sync/Axiom.git
cd Axiom
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate       # Linux/macOS
# .venv\Scripts\activate       # Windows PowerShell
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Only Flask is declared. Do not commit `.venv/` or the generated SQLite database.

### 4. Configure a secret key

For local development, the fallback key in `config.py` is available. For any shared or deployed environment, set a private key before startup:

```bash
export AXIOM_SECRET_KEY="replace-with-a-long-random-value"
export AXIOM_SECURE_COOKIES=1   # use 1 only when served over HTTPS
```

### 5. Initialize the database

```bash
flask --app app init-db
```

This creates `instance/axiom.sqlite3` from `database/schema.sql`. It is intentionally ignored by Git.

### 6. Create an administrator/demo account

No default account or demo password is included. After initialization, open a Flask shell and create an administrator using the application’s password-hashing model function:

```bash
flask --app app shell
```

```python
from models.user import create
create("Axiom Administrator", "admin@example.edu", "replace-with-a-strong-password", "admin")
```

The command is an instruction only; no account has been created in this repository. Teacher accounts can then be created from the admin dashboard.

### 7. Start the application

```bash
flask --app app run --debug
```

Open the local URL printed by Flask. Debug mode is for local development only.

## Testing

The written suite uses temporary SQLite files and Python’s `unittest` framework. It has not been executed here.

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
```

Read [docs/testing.md](docs/testing.md) for test IDs, levels, defect tracking, and execution notes.

## Security considerations

- Passwords are stored using Werkzeug password hashes, never plaintext.
- Registration creates student accounts only; elevated roles require an administrator.
- Protected routes reload active users and enforce role permissions.
- All SQL values use parameterized queries; foreign keys are enabled per connection.
- POST requests require a per-session CSRF token; autosave sends it in `X-CSRFToken`.
- Exam deadlines and grading are server-authoritative; JavaScript is only a usability layer.
- Attempt ownership and quiz-question membership are checked before reads/writes.
- Active student exam responses omit `correct_option`.
- Jinja autoescaping protects user-generated text in HTML templates.
- Production deployments must use a strong `AXIOM_SECRET_KEY`, HTTPS, secure cookies, and a production WSGI setup.

## Limitations

- The application currently supports MCQ questions only.
- The runtime database is local SQLite; there is no multi-server database or background job for deadline sweeps.
- Expired attempts are finalized when a relevant request reaches the server.
- The included UI is a semester-project interface, not a full production design system.
- Screenshots, deployment, and test execution are not yet recorded as completed activities.
- No migration framework is included; schema changes require careful database handling.

## Future improvements

- Add a migration strategy and production database option.
- Add question reordering, quiz deletion, richer question types, and import/export.
- Add pagination, audit logs, stronger admin safeguards, and rate limiting.
- Add automated browser/system tests and coverage reporting.
- Add background expiry processing, email notifications, accessibility audit, and deployment automation.

## Group contributions

The following allocation is a proposed responsibility split and requires confirmation by both group members. It does not claim an independently verified work history.

| Member | Proposed responsibilities | Confirmation |
| --- | --- | --- |
| Muhammad Aun Anis (24P-3017) | Backend/application structure, database integration, authentication and examination workflow review | Required from member |
| Abdul Saboor Khan (24P-3006) | Frontend/template work, documentation, interface review, and test-case review | Required from member |

Both members should update this table if the actual contribution split differs.

## License

No license has been selected yet for this semester project. Add the university/group-approved license before public redistribution.
