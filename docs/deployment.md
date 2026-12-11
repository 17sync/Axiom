# Deployment and partner setup

These are written instructions only. They have not been executed in this restricted environment.

## Prerequisites

Install Python 3 on the target development machine. No system configuration changes are required by Axiom. Ensure the repository is cloned and the current directory is the repository root.

## Virtual environment and dependency installation

```bash
python3 -m venv .venv
source .venv/bin/activate       # Linux/macOS
# .venv\Scripts\activate       # Windows PowerShell
python -m pip install -r requirements.txt
```

## Database initialization

```bash
flask --app app init-db
```

The command creates `instance/axiom.sqlite3` using `database/schema.sql`. Do not commit that generated file.

## Administrator and demo accounts

There are no default/demo accounts. Create a local administrator after initialization:

```bash
flask --app app shell
```

```python
from models.user import create
create("Axiom Administrator", "admin@example.edu", "use-a-strong-local-password", "admin")
```

Use the administrator dashboard to create teacher accounts. Students can use public registration. Never place real passwords in the repository.

## Configuration and startup

```bash
export AXIOM_SECRET_KEY="long-private-random-value"
export AXIOM_SECURE_COOKIES=1   # only with HTTPS
flask --app app run --debug
```

Use debug mode only on a private development machine. For deployment, place Flask behind an appropriate production WSGI server and HTTPS reverse proxy; a production server configuration is not included in this semester project.

## Backup and restore

Stop writes to the local application, then copy `instance/axiom.sqlite3` to a protected backup location. Restore by replacing the runtime database with a known-good backup before starting the application. Do not put backups, passwords, or personal student data in Git. A future deployment should add scheduled backups, retention, encryption, and restore verification.

## Troubleshooting

| Symptom | Checks |
| --- | --- |
| `ModuleNotFoundError: flask` | Activate `.venv` and install `requirements.txt`. |
| `no such table` | Run `flask --app app init-db` from the repository root. |
| Login redirects repeatedly | Check that the account is active and that `AXIOM_SECRET_KEY` is stable between requests. |
| Secure-cookie session unavailable locally | Set `AXIOM_SECURE_COOKIES=0` unless the local server uses HTTPS. |
| Port already in use | Stop the conflicting local process or choose a different Flask port. |
| Tests touch real data | Confirm the suite uses `TestConfig.DATABASE` and a temporary directory; do not point it at `instance/`. |

