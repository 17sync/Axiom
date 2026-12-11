# High-level system architecture

```mermaid
flowchart TB
    User[Visitor / Student / Teacher / Administrator]
    Browser[Browser: HTML forms, CSS, vanilla exam.js]
    App[Flask application factory: app.py]
    Blueprints[Blueprints: auth, admin, teacher, student, quiz]
    Security[Common auth, role, CSRF, validation helpers]
    Models[Model/data-access modules: user, question, quiz, attempt]
    DBHelper[database/db.py: request-scoped sqlite3]
    Schema[database/schema.sql]
    SQLite[(instance/axiom.sqlite3)]

    User --> Browser
    Browser --> App
    App --> Blueprints
    Blueprints --> Security
    Blueprints --> Models
    Models --> DBHelper
    DBHelper --> SQLite
    Schema -. initializes .-> SQLite
    App --> Templates[templates/ Jinja views]
    App --> Static[static/ CSS and JavaScript]
    Templates --> Browser
    Static --> Browser
```

