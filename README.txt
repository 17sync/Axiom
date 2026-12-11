AXIOM — ONLINE EXAMINATION AND QUIZ PORTAL

Group members:
- Muhammad Aun Anis (24P-3017)
- Abdul Saboor Khan (24P-3006)

Description:
Axiom is a Flask and SQLite university examination portal. Administrators manage users, teachers create MCQ quizzes, and students complete timed examinations with automatic grading and results.

Directory contents:
- app.py, config.py, requirements.txt: application entry point and configuration
- database/: SQLite connection helper and schema
- models/: data-access and grading modules
- routes/: authentication and role-specific routes
- templates/ and static/: HTML, CSS, and JavaScript interface
- tests/: unittest suite, written but not executed in this environment
- docs/: project, architecture, deployment, design, requirements, and testing documents
- diagrams/: Mermaid diagrams
- reviews/: review templates awaiting human completion

Partner setup:
1. Clone the repository and enter it.
2. Create a virtual environment: `python3 -m venv .venv`
3. Activate it and install dependencies: `python -m pip install -r requirements.txt`
4. Initialize SQLite: `flask --app app init-db`
5. Create an administrator with `flask --app app shell` and:
   `from models.user import create; create("Axiom Administrator", "admin@example.edu", "strong-password", "admin")`
6. Run locally with: `flask --app app run --debug`

Demo accounts:
No demo account or password is included or created. The partner should create local accounts using the administrator instructions in README.md and must not commit credentials or the generated SQLite database.

See README.md for the complete project description, security notes, limitations, and future improvements.
