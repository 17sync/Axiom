# Architecture evaluation

## Candidate A — Flask blueprint modular monolith (selected)

One Flask application contains route blueprints, function-oriented model/data-access modules, a shared SQLite connection helper, server-rendered templates, and static assets. Modules are separated by responsibility but deployed together.

## Candidate B — REST API plus separate single-page frontend

A Flask JSON API could serve a React/Vue/vanilla client hosted separately. It would separate presentation and backend deployment, but would add API contracts, cross-origin/session concerns, a build/deployment toolchain, and more moving parts.

## Evaluation

| Criterion | Candidate A: Flask monolith | Candidate B: API + separate frontend |
| --- | --- | --- |
| Maintainability | High for this small codebase; routes and templates are close | Lower initially; duplicated contracts and separate projects |
| Simplicity | High; one Python dependency and one deployment unit | Lower; API, client, build, and integration setup |
| Scalability | Adequate for a semester project and small deployment; SQLite limits horizontal scaling | Better separation if a larger team/system is justified |
| Security | Fewer boundaries; server-rendered forms and shared session context are direct | More boundary security work: CORS, API auth, token handling |
| Testability | Flask test client can exercise complete flows with a temporary DB | Requires API tests plus client tests and contract coordination |

## Selected architecture

Candidate A is appropriate because Axiom is a small educational portal with three roles, a relational local database, and a requirement to remain understandable. The application factory in `app.py` registers the auth, admin, teacher, student, and quiz blueprints. Routes handle HTTP and authorization; model modules handle queries and grading; `database/db.py` manages request-scoped SQLite access; Jinja templates render the interface.

This choice does not claim that SQLite or a single process is production-scale. If load, availability, or team size grows, the boundary between route/model modules can become an API or service boundary after requirements justify that complexity.

