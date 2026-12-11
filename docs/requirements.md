# Requirements specification

## Actors

- **Visitor:** unauthenticated person who can view the landing page and use login/registration.
- **Student:** registered active user who takes examinations and sees personal results.
- **Teacher:** elevated user who manages owned questions/quizzes and reviews owned attempts.
- **Administrator:** elevated user who manages users/roles and views platform quizzes/statistics.
- **System:** Flask application, SQLite database, session, and server clock acting together.

## Functional requirements

| ID | Requirement |
| --- | --- |
| FR-01 | The system shall allow public registration of student accounts only. |
| FR-02 | The system shall authenticate users using hashed passwords and sessions. |
| FR-03 | The system shall allow an administrator to create, edit, delete, activate/deactivate, and assign roles to users. |
| FR-04 | The system shall allow an administrator to view platform statistics and all quizzes. |
| FR-05 | The system shall allow a teacher to create and edit quizzes with title, description, duration, marks, and availability values. |
| FR-06 | The system shall allow a teacher to create, edit, and delete owned four-option MCQ questions. |
| FR-07 | The system shall allow a teacher to assign questions and marks to an owned quiz. |
| FR-08 | The system shall allow a teacher to publish and unpublish an owned quiz. |
| FR-09 | The system shall allow an eligible student to start an available published quiz. |
| FR-10 | The system shall record a server-side start time and deadline for each attempt. |
| FR-11 | The system shall save valid student answers and reject questions outside the attempt’s quiz. |
| FR-12 | The system shall automatically grade submitted/expired attempts and calculate score and percentage. |
| FR-13 | The system shall prevent unauthorized attempt access and repeat submission. |
| FR-14 | The system shall show students their own results/history and teachers results for owned quizzes. |

## Non-functional requirements

| ID | Requirement |
| --- | --- |
| NFR-01 | The system shall use Python, Flask, SQLite, HTML, CSS, and vanilla JavaScript only. |
| NFR-02 | Passwords, sessions, CSRF tokens, and user input shall be handled securely. |
| NFR-03 | SQL shall be parameterized and the schema shall enforce relational constraints. |
| NFR-04 | The interface shall be responsive and usable on desktop, tablet, and mobile widths. |
| NFR-05 | The code shall be modular, readable, and understandable to undergraduate developers. |
| NFR-06 | Test cases shall use isolated temporary databases and must not depend on production data. |
| NFR-07 | Errors shall not expose passwords, SQL, stack traces, or other sensitive internals to users. |

## Use cases

### UC-01 — Register and log in

- **Actor:** Visitor
- **Preconditions:** No active session is required.
- **Main flow:** Visitor submits name/email/password; system validates fields; student account is created with a password hash; visitor logs in; system creates a session and redirects to the student dashboard.
- **Alternative flows:** Duplicate email or invalid fields produce a safe validation message; inactive or incorrect credentials are rejected.

### UC-02 — Manage an assessment

- **Actor:** Teacher
- **Preconditions:** Active teacher session; database initialized.
- **Main flow:** Teacher creates a quiz, creates MCQs, assigns questions/marks, edits availability, publishes, and reviews attempts.
- **Alternative flows:** Invalid fields are rejected; a non-owned quiz/question returns an authorization-safe not-found response.

### UC-03 — Take an examination

- **Actor:** Student
- **Preconditions:** Active student session; quiz is published and available.
- **Main flow:** Student starts quiz; server creates deadline; student selects answers; autosave requests are validated; student submits; server grades using stored correct options; result is shown.
- **Alternative flows:** Refresh preserves the server deadline; expired access triggers grading as expired; invalid/foreign answers are rejected; a second submit is rejected.

### UC-04 — Govern users

- **Actor:** Administrator
- **Preconditions:** Active administrator session.
- **Main flow:** Administrator views counts and users, creates/edits roles, toggles activation, deletes accounts, and views all quizzes.
- **Alternative flows:** Invalid or duplicate account details are rejected; non-admin users receive 403.

## Requirements traceability matrix

| Requirement group | Implementation | Test/document evidence |
| --- | --- | --- |
| FR-01–02 | `routes/auth.py`, `models/user.py` | `tests/test_authentication.py` |
| FR-03–04 | `routes/admin.py`, admin templates | `tests/test_authorization.py`, README role table |
| FR-05–08 | `routes/teacher.py`, `models/quiz.py`, `models/question.py` | `tests/test_quizzes.py` |
| FR-09–13 | `routes/quiz.py`, `models/attempt.py`, `database/schema.sql` | `tests/test_examinations.py`, security notes |
| FR-14 | student/teacher result routes and templates | `tests/test_authorization.py`, `docs/evolution.md` |
| NFR-01, 05 | requirements and repository structure | `docs/design.md`, README stack |
| NFR-02–03, 07 | CSRF helper, password hashing, parameterized SQL, error handlers | `docs/ARCHITECTURE.md`, `tests/test_authentication.py` |
| NFR-04 | responsive `static/css/style.css` and templates | frontend inspection |
| NFR-06 | `tests/test_base.py` temporary database setup | `docs/testing.md` |

