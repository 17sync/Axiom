# Axiom

Axiom is a Python/Flask online examination and quiz portal for the university semester project.

## Project members

- Muhammad Aun Anis (24P-3017)
- Abdul Saboor Khan (24P-3006)

## Stack

Python 3, Flask, SQLite via the built-in `sqlite3` module, HTML5, CSS3, and vanilla JavaScript. Flask is the only external dependency.

## Backend coverage

The backend includes public student registration, hashed-password login, session authentication, role-based access control, admin account/statistics management, teacher question and quiz management, student quiz discovery, server-authoritative timed attempts, individual answer saving, automatic submission/grading, score percentages, and teacher attempt reports.

Stage 3 adds reusable input validation, session CSRF protection for state-changing requests, current-database role checks, generic error handling, and an unexecuted isolated `unittest` suite under `tests/`.

The SQLite schema is normalized across `users`, `questions`, `quizzes`, `quiz_questions`, `attempts`, and `attempt_answers`, with foreign keys, checks, uniqueness rules, and indexes.

## Setup for the developer

This repository intentionally contains source only. The developer may install the dependency listed in `requirements.txt`, then initialize the database with the Flask CLI before running the application. Do not commit the generated SQLite file. Configure a strong `SECRET_KEY` for any non-development deployment.

## Remaining work

The initial templates are functional but intentionally minimal. The next frontend stage should improve responsive layouts, navigation, date/status presentation, quiz question assignment/editing UI, CSRF protection, and the client-side countdown display. The backend should be extended with CSRF tokens before public deployment and with automated tests for all authorization and timing cases.
