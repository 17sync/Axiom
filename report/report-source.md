# Axiom — Online Examination and Quiz Portal

## Complete Semester Project Report

**Course:** Software Construction and Development  
**Institution:** *[Institution name — to be completed]*  
**Instructor:** *[Instructor name — to be completed]*  
**Submission date:** *[Date — to be completed]*  

**Group members**

- Muhammad Aun Anis (24P-3017)
- Abdul Saboor Khan (24P-3006)

> **Document status:** This is the complete academic report source. Binary DOCX and PDF generation was not possible in the current environment because no document-generation library, Markdown converter, office suite, or Python runtime was available. The generation instructions and script are provided in `report/generate_report.py`. Unexecuted tests, unperformed deployment, absent screenshots, uncompleted reviews, and contribution confirmation are never presented as completed work.

---

# Abstract

Axiom is an online examination and quiz portal developed as a Software Construction and Development semester project. The system addresses the need for a small, understandable, and secure university assessment platform that brings account management, quiz authoring, timed examination, automatic marking, and result review into a single workflow. It is implemented with Python, Flask, SQLite through Python’s built-in `sqlite3` module, Jinja2 templates, HTML5, CSS3, and vanilla JavaScript. Flask is the only declared external Python dependency.

The system defines three operational roles. Administrators manage registered accounts, roles, activation state, platform statistics, and quiz visibility. Teachers create and edit four-option multiple-choice questions, assemble quizzes, set duration and availability windows, publish assessments, and review student attempts. Students register as students, log in, see eligible examinations, complete server-timed attempts, save answers automatically, submit once, and view calculated results. The server records each attempt’s start time and deadline, validates ownership and quiz availability, prevents foreign-question answer writes, and grades against stored correct options only when an attempt is submitted or expires.

The project also demonstrates software construction practices. The Flask application is organized as a modular monolith using an application factory and feature blueprints. The database is normalized across users, questions, quizzes, the quiz-question relationship, attempts, and attempt answers. Stage 3 introduced a reusable validation module, per-session CSRF protection, database-backed role checks, generic error handling, and an isolated `unittest` suite using temporary databases. The tests are written but were deliberately not executed in the restricted development environment; therefore this report does not claim test passage, deployment success, or production readiness.

This report presents the project background, requirements, design, architecture alternatives, implementation, refactoring, evolution, testing plan, reviews, configuration management, deployment instructions, limitations, and future work. It includes Mermaid diagrams from the repository, code excerpts from the actual implementation, traceability tables, appendices, and explicit placeholders where academic or group information remains to be confirmed.

**Keywords:** online examination, Flask, SQLite, MCQ assessment, role-based access control, server-side timing, automatic grading, software construction.

---

# Acknowledgements

*[Placeholder — to be completed by the group. Insert acknowledgements for the course instructor, department, institution, and any permitted academic or technical support. No acknowledgement is claimed by this repository until the group confirms the final wording.]*

---

# Table of Contents

1. Introduction and Process  
2. Requirements  
3. Design  
4. Architecture  
5. Implementation  
6. Refactoring, Legacy Code and Evolution  
7. Testing and Reviews  
8. Configuration, Release and Deployment  
9. Conclusion  
References  
Appendix A — Functional Requirements  
Appendix B — Detailed Use Cases  
Appendix C — Requirements Traceability Matrix  
Appendix D — Database Schema  
Appendix E — UML and ER Diagrams  
Appendix F — Test Cases  
Appendix G — Review Checklists  
Appendix H — User Manual  
Appendix I — Installation and Deployment Guide  
Appendix J — Sample Data and Demonstration Accounts

*When converted to DOCX/PDF, this heading is intended to become an automatically generated table of contents. The final converter should refresh fields after pagination.*

---

# List of Figures

**Figure 1.** Axiom high-level system architecture  
**Figure 2.** Axiom use case model  
**Figure 3.** Module-oriented UML class diagram  
**Figure 4.** Student examination sequence  
**Figure 5.** Examination submission activity  
**Figure 6.** Axiom entity relationship diagram  
**Figure 7.** Public landing-page wireframe  
**Figure 8.** Student dashboard wireframe  
**Figure 9.** Examination interface wireframe  
**Figure 10.** Results interface wireframe

Figures 1–6 are represented in Mermaid files in `diagrams/`. Figures 7–10 are text wireframes because screenshots have not been captured.

---

# List of Tables

**Table 1.** Project objectives  
**Table 2.** Stakeholders  
**Table 3.** Proposed team responsibilities requiring confirmation  
**Table 4.** Functional requirements  
**Table 5.** Non-functional requirements  
**Table 6.** Requirements prioritization  
**Table 7.** Requirements traceability matrix  
**Table 8.** Architecture alternatives  
**Table 9.** Database entities  
**Table 10.** Test case summary  
**Table 11.** Test execution status  
**Table 12.** Release and change-control record  
**Table 13.** Defect reporting format  

---

# Group Member Contribution Statement

The allocation below is a proposed statement based on the project’s staged work and must be confirmed by both members before submission. It does not fabricate a verified work history.

| Member | Proposed responsibility areas | Confirmation status |
| --- | --- | --- |
| Muhammad Aun Anis (24P-3017) | Backend/application structure, database integration, authentication, examination workflow review, and server-side security concerns | Requires member confirmation |
| Abdul Saboor Khan (24P-3006) | Frontend/template work, responsive interface, project documentation, interface review, and test-case review | Requires member confirmation |

Both members contributed to the project as a group activity in the repository, but the exact individual allocation, dates, and effort must be confirmed by the group. The review templates in `reviews/` remain intentionally incomplete.

---

# Chapter 1 — Introduction and Process

## 1.1 Background

Assessment is a central activity in university education. Quizzes and examinations provide feedback to students, help teachers measure learning outcomes, and give academic departments evidence about course progress. A paper-based or manually coordinated online process creates several recurring problems: question authoring is separated from delivery, timing is difficult to enforce consistently, answers may be recorded in different formats, and marking can be slow or error-prone. Even when a learning management platform exists, a semester project benefits from understanding the construction of a focused assessment workflow from first principles.

Axiom was developed as a lightweight online examination and quiz portal. The project deliberately uses a small technology stack so that the group can explain every major part of the system. Flask provides routing and server-rendered templates; SQLite provides relational persistence without requiring a separate database service; HTML, CSS, and vanilla JavaScript provide the interface. The result is a modular educational application rather than a claim to replace a university-wide learning-management or proctoring system.

## 1.2 Problem statement

The project addresses the following problem:

> A university semester project needs a maintainable portal through which authorized teachers can create MCQ assessments and students can complete fair, timed attempts, while administrators retain control over accounts and roles.

The platform must protect the examination workflow. A student should not be able to start an unpublished or unavailable quiz, write answers into another student’s attempt, extend a deadline by refreshing the browser, submit an attempt repeatedly, or receive correct answers before submission. These requirements make the project more than a collection of forms: they require a coherent data model, authorization boundaries, server-side time handling, and an explicit grading operation.

## 1.3 Motivation

The motivation is both practical and educational. Practically, a unified portal can reduce the friction around creating, distributing, and marking small assessments. Educationally, the project provides a compact setting in which to apply software construction concepts: modular design, relational modeling, input validation, secure sessions, refactoring, testing strategy, source control, and software evolution.

The examination engine is especially useful as a construction exercise. The browser can display a countdown and send autosave requests, but it cannot be trusted as the authority for time or marks. The server therefore stores `started_at` and `deadline_at`, validates each request, and calculates scores from the database. This separation between user-interface convenience and business authority is a central project decision.

## 1.4 Objectives

Table 1 presents the project objectives.

| ID | Objective |
| --- | --- |
| O-01 | Provide authentication and secure student registration. |
| O-02 | Provide administrator account and role governance. |
| O-03 | Provide teacher tools for MCQ question and quiz management. |
| O-04 | Provide students with available, upcoming, and completed assessment views. |
| O-05 | Provide server-authoritative timed attempts and automatic grading. |
| O-06 | Use a normalized SQLite design with constraints and parameterized SQL. |
| O-07 | Apply construction practices through modular code, validation, refactoring, tests, and documentation. |

## 1.5 Scope

### In scope

- Public student registration and login/logout.
- Password hashing through Werkzeug utilities.
- Session management and role-based route protection.
- Administrator user creation, editing, deletion, activation, and role assignment.
- Teacher-owned four-option MCQ question bank.
- Quiz title, description, duration, marks, availability, publication state, and question assignment.
- Student examination start, answer autosave, deadline checks, submission, grading, percentage calculation, and result history.
- Teacher attempt listings and individual aggregate result views.
- Responsive Jinja templates, CSS, and vanilla JavaScript.
- SQLite schema, initialization instructions, tests, reviews, diagrams, and project documentation.

### Out of scope

- Essay or free-text marking.
- Partial credit or multiple-correct answer types.
- Browser lockdown, remote proctoring, identity-provider integration, email, payment, or notifications.
- Background task processing for all expired attempts; expiry is finalized when a relevant request reaches the server.
- Production multi-server deployment and operational monitoring.
- A migration framework.

## 1.6 Intended users and stakeholders

The intended operational users are students, teachers, and administrators. The instructor and department are stakeholders in the academic evaluation of the project. The project team is also a stakeholder because the system must remain understandable and maintainable by undergraduate developers.

| Stakeholder | Expectations |
| --- | --- |
| Students | Fair timing, clear questions, reliable autosave, understandable results |
| Teachers | Efficient authoring, scheduling, publication, and performance review |
| Administrators | Account governance, role assignment, activation control, platform visibility |
| Course instructor | Evidence of requirements, design, implementation, construction practices, and honest validation status |
| Project team | Small stack, readable modules, reviewable commits, and future extensibility |

## 1.7 Limitations

Axiom is a semester-scale educational system. SQLite is appropriate for a small local deployment but is not presented as a horizontally scaled production datastore. The system supports only MCQs, and the UI does not replace accessibility, security, load, or usability assurance by a production team. No screenshots have been captured in the repository. Tests are written but have not been executed in the restricted environment. Personal and peer reviews are templates awaiting human completion. No deployment has been performed or claimed.

## 1.8 Selected life cycle model

The project follows an iterative and incremental life cycle. Four practical stages were used:

1. Foundation and backend: application structure, database, models, routes, security-sensitive examination logic, and initial templates.
2. Frontend: shared layout, dashboards, responsive styling, examination navigation, countdown display, autosave interaction, and result views.
3. Testing/security/refactoring: validation utility, CSRF protection, current-role checks, generic errors, isolated unittest files, refactoring record, evolution record, and review templates.
4. Documentation/final preparation: project documentation, architecture comparison, requirements traceability, Mermaid diagrams, deployment instructions, and submission plan.

This model was selected because requirements could be decomposed into usable increments and because the interface needed to be refined against the actual backend contracts. It also allowed the team to review the high-risk examination flow more than once instead of waiting until the end of a waterfall sequence.

## 1.9 Software development process

The process begins with repository inspection and constraint identification. Requirements are mapped to modules, tables, routes, templates, and documentation. A coherent increment is implemented, statically reviewed, and committed. Security and ownership are reviewed at the route/model boundary. Tests are written against temporary databases but remain explicitly marked as unexecuted when the environment does not permit execution. Documentation records actual behavior, not intended behavior.

The process infrastructure includes Git and GitHub for version control, a repository-level `.gitignore`, `requirements.txt` for the single dependency, Markdown documentation, Mermaid diagrams, Flask’s application factory, SQLite schema initialization, and the Python `unittest` framework. The repository uses a `main` branch and incremental commits; the working tree is maintained clean after committed stages.

## 1.10 Levels of process definition

At the **organizational level**, the project follows the course’s software construction and documentation expectations. At the **project level**, Axiom defines roles, scope, staged deliverables, security boundaries, and a proposed contribution allocation. At the **iteration level**, each stage has a focus and a review criterion. At the **task level**, code changes are made in the module or document most directly responsible for the requirement. The process is lightweight because the project team and scope are small, but it is explicit enough to support review.

## 1.11 Process improvement

The current process can be improved with acceptance criteria for every functional requirement, a shared issue tracker, test execution in continuous integration, scheduled peer inspections, a formal definition of done, and a contribution log confirmed by both members. A future iteration should also add a migration plan before schema changes and a release checklist that includes security configuration, backup verification, and accessibility review.

## 1.12 PSP and TSP considerations

Personal Software Process (PSP) ideas are relevant at the individual level: estimate work, record defects, review before integration, and compare planned versus actual effort. The repository does not contain completed PSP time or defect logs, so no numerical PSP performance claim is made.

Team Software Process (TSP) ideas are relevant at the group level: agree on goals, define responsibilities, manage risks, review quality, and communicate through version control. The proposed responsibilities are documented, but they require confirmation. The group should complete the contribution and review records before submission rather than treating repository commits as proof of individual effort.

## 1.13 Development tools and workflow

The project uses Git/GitHub, a shell/editor, Flask, SQLite, Jinja2, CSS, JavaScript, Markdown, and Mermaid. No Node.js, frontend framework, Docker, ORM, or package manager beyond the documented Python dependency is required. Development follows a source-inspection → implementation → static review → commit/push workflow. Application execution, migrations, test execution, and deployment are partner tasks under the documented setup instructions and were not performed here.

---

# Chapter 2 — Requirements

## 2.1 Requirements elicitation

The requirements were derived from the project brief: three roles, quiz/question authoring, timed examinations, automatic grading, secure authentication, normalized persistence, and a minimal technology stack. They were refined by inspecting the actual route and model responsibilities. For example, the broad requirement “students take exams” became the smaller requirements to check publication and availability, create a server-side attempt, list questions without correct options, save a member answer, enforce the deadline, grade the attempt, and expose only the owner’s result.

The requirements are intentionally written with “shall” statements so they can be traced to code, schema, tests, or documentation. A requirement is not considered verified merely because its route exists: the planned test status remains separate from implementation status.

## 2.2 Actors and roles

The Visitor actor is unauthenticated and can access the landing, registration, and login pages. The Student actor is created through public registration and can only receive the student role from that flow. The Teacher and Administrator roles are controlled through the administrator module. The System actor represents Flask, the session, the SQLite database, and the server clock as cooperating technical components.

## 2.3 Functional requirements

| ID | Functional requirement | Priority |
| --- | --- | --- |
| FR-01 | Register a student with validated name, email, and password. | Must |
| FR-02 | Hash passwords and authenticate active users. | Must |
| FR-03 | Log out and clear the session. | Must |
| FR-04 | Protect routes using current user identity and role. | Must |
| FR-05 | Allow administrators to view platform counts and users. | Must |
| FR-06 | Allow administrators to create, edit, delete, activate/deactivate, and assign roles. | Must |
| FR-07 | Allow administrators to view all quizzes. | Should |
| FR-08 | Allow teachers to create/edit quizzes with duration, marks, and availability. | Must |
| FR-09 | Allow teachers to create/edit/delete four-option MCQs. | Must |
| FR-10 | Allow teachers to assign questions and marks to quizzes. | Must |
| FR-11 | Publish and unpublish teacher-owned quizzes. | Must |
| FR-12 | Display available, upcoming, and completed student assessment information. | Must |
| FR-13 | Start only a published and available quiz. | Must |
| FR-14 | Record attempt start/deadline on the server. | Must |
| FR-15 | Save valid answers individually. | Must |
| FR-16 | Submit, expire, grade, and calculate percentages. | Must |
| FR-17 | Prevent unauthorized, foreign-question, expired, or repeat submission operations. | Must |
| FR-18 | Display student and teacher result summaries appropriate to ownership. | Must |

## 2.4 Non-functional requirements

| ID | Non-functional requirement | Priority |
| --- | --- | --- |
| NFR-01 | Use Python, Flask, SQLite, HTML, CSS, and vanilla JavaScript. | Must |
| NFR-02 | Keep dependencies minimal and do not use an ORM or frontend framework. | Must |
| NFR-03 | Store passwords as hashes and use parameterized SQL. | Must |
| NFR-04 | Enforce CSRF protection for state-changing requests. | Must |
| NFR-05 | Keep the UI responsive and consistent. | Should |
| NFR-06 | Return safe generic error pages without sensitive details. | Must |
| NFR-07 | Keep modules understandable and testable with temporary databases. | Should |
| NFR-08 | Apply relational constraints and indexes. | Must |

## 2.5 System constraints

The stack must remain minimal. The developer environment is NixOS with restrictions against installing packages, downloading dependencies, running the application, starting servers, running tests, or modifying system configuration. The report therefore distinguishes source creation from execution evidence. At deployment time, the partner may install the single dependency declared in `requirements.txt` on an appropriate machine.

The system uses local SQLite. It has no external scheduler, so automatic expiry occurs when a relevant request observes that the server deadline has passed. The JavaScript countdown cannot extend a server deadline and is not the grading authority.

## 2.6 Detailed use cases

### UC-01 — Register student

**Actor:** Visitor.  
**Preconditions:** Registration page is reachable; no authentication is required.  
**Main flow:** The visitor enters full name, email, and password. The server validates text length, email shape, password length, and uniqueness. The server creates a student with a Werkzeug password hash and redirects to login.  
**Alternative flows:** Missing or malformed fields return the form with a safe message. A duplicate email is rejected.  
**Postcondition:** A new student row exists, or no row is created on failure.

### UC-02 — Authenticate user

**Actor:** Visitor or registered user.  
**Preconditions:** The user has an account.  
**Main flow:** The user sends email and password. The server checks the hash and active state, clears any old session, stores the user ID and role, and redirects to the role dashboard.  
**Alternative flows:** Incorrect credentials and inactive users receive the same safe error.  
**Postcondition:** A valid user has a new session; logout clears it.

### UC-03 — Manage users

**Actor:** Administrator.  
**Preconditions:** Active administrator session and initialized database.  
**Main flow:** Admin views counts and users, opens the account form, validates name/email/password/role, creates or updates the account, and can delete an account through a POST action.  
**Alternative flows:** A non-admin receives 403; missing records return 404; duplicate or invalid account data is rejected.  
**Postcondition:** The database reflects the approved account action.

### UC-04 — Build and publish quiz

**Actor:** Teacher.  
**Preconditions:** Active teacher session.  
**Main flow:** Teacher creates a quiz, creates MCQs with four options and a correct option, assigns questions and marks, edits metadata/availability, then toggles publication.  
**Alternative flows:** Invalid title, duration, marks, option, or date order is rejected. Teacher-owned checks prevent changes to another teacher’s data.  
**Postcondition:** A quiz is persisted as draft or published.

### UC-05 — Take examination

**Actor:** Student.  
**Preconditions:** Active student session; quiz is published and within availability.  
**Main flow:** Student posts start. The server checks availability and creates an attempt with server timestamps. The exam view receives question text/options without correct options. Each selection sends an authenticated, CSRF-protected autosave request. The student submits; the server validates the attempt, loads correct options internally, calculates weighted score/percentage, stores status and timestamp, and redirects to the result.  
**Alternative flows:** Existing in-progress attempt is resumed; deadline causes expiry; invalid question/option is rejected; unauthorized attempt returns a safe failure; repeat submission returns conflict.  
**Postcondition:** A submitted or expired attempt has immutable result fields for display.

### UC-06 — Review result

**Actor:** Student or owning teacher.  
**Preconditions:** The requested attempt exists and belongs to the actor’s student/teacher boundary.  
**Main flow:** The route loads aggregate status, score, percentage, and correct/incorrect/unanswered counts. It renders only the authorized summary.  
**Alternative flows:** Missing or foreign attempts return 404.  
**Postcondition:** No unauthorized result data is exposed.

## 2.7 Requirements prioritization

Must requirements define the minimum secure examination path. Should requirements improve administration or presentation. Could requirements are future improvements such as question import/export, advanced analytics, and richer question types. Won’t requirements for this release include proctoring, essay marking, payments, and production-scale operations.

## 2.8 Requirements traceability

The full traceability matrix appears in Appendix C and `docs/requirements.md`. In summary, authentication maps to `routes/auth.py` and `models/user.py`; role governance maps to `routes/admin.py` and `routes/common.py`; quiz authoring maps to `routes/teacher.py`, `models/quiz.py`, and `models/question.py`; examinations map to `routes/quiz.py` and `models/attempt.py`; persistence maps to `database/schema.sql`; validation maps to `utils/validation.py`; and test intent maps to the files under `tests/`.

---

# Chapter 3 — Design

## 3.1 Design approach

Axiom uses a modular, server-rendered design. The design separates HTTP concerns from persistence and grading while avoiding unnecessary abstraction. Feature boundaries are expressed as Flask blueprints. Model modules contain query functions and business operations. Templates render the authorized data supplied by routes. The static exam JavaScript improves navigation and autosave feedback but does not duplicate authority over time or grading.

## 3.2 Object-oriented design and actual implementation

The project does not create a large object model. It defines a `Config` class and relies on Flask’s application object while domain behavior is function-oriented. This is a deliberate refinement: adding classes only for data records would add ceremony without improving the small system’s responsibilities. The class diagram in Appendix E therefore labels real Python modules as `<<module>>` artifacts and avoids claiming that `User`, `Quiz`, or `Attempt` classes exist.

The approach still applies object-oriented design concerns: encapsulated responsibilities, interfaces between modules, information hiding, and dependency direction. Routes do not construct SQL for every operation; they call model functions. The database helper hides connection lifecycle. The validation utility hides common parsing rules.

## 3.3 Unified Process perspective

The project can be explained using the Unified Process disciplines without claiming a full formal UP toolchain. Inception established the portal problem, roles, scope, and constraints. Elaboration clarified the relational model, security boundary, and examination lifecycle. Construction produced the backend, templates, frontend, security changes, tests, and documentation in increments. Transition is represented by partner setup, packaging, and report preparation; it is planned rather than completed deployment.

## 3.4 System design

The main flow begins at the browser and enters `app.py`, which registers feature blueprints. Authentication routes call user model functions. Protected routes use decorators from `routes/common.py`. Teacher and student routes call quiz/question/attempt model functions. `database/db.py` supplies a request-scoped SQLite connection with foreign keys enabled. Jinja templates use context-provided user and CSRF information. The examination browser sends answer autosave requests to `/quiz/attempts/<attempt_id>/answers` and final submission to `/quiz/attempts/<attempt_id>/submit`.

## 3.5 Module relationships

The application factory depends on configuration, database initialization, and blueprints. Blueprints depend on common authorization and validation helpers. Models depend on the database helper. `attempt.py` depends on quiz-question and question rows for grading but does not return correct options to the active exam template. This creates a clear boundary between data needed for a student view and data needed internally for grading.

## 3.6 Database design

The design uses six tables and one relationship table. `users` is the identity root. `questions` and `quizzes` are teacher-owned. `quiz_questions` resolves the many-to-many relationship and stores per-quiz marks/order. `attempts` captures the student’s timed interaction with a quiz. `attempt_answers` captures one selected option per question. Composite primary keys prevent duplicate relationship/answer rows, and foreign keys protect referential integrity.

The score is calculated from `quiz_questions.marks`, not merely the number of rows. The result breakdown starts with the quiz’s assigned questions and left joins saved answers so a question with no autosave is still counted as unanswered.

## 3.7 UML, ER, sequence, and activity diagrams

**Figure 1 / system architecture** shows the browser, Flask application, blueprints, security helpers, model modules, database helper, schema, templates, and static assets.  
**Figure 2 / use case diagram** shows the four actor types and their system responsibilities.  
**Figure 3 / module-oriented class diagram** documents actual modules rather than invented domain classes.  
**Figure 4 / sequence diagram** follows a student from start request through availability check, attempt creation, question rendering, autosave, and grading.  
**Figure 5 / activity diagram** shows ownership, deadline, answer validation, submission, and result branches.  
**Figure 6 / ER diagram** shows the actual schema relationships.

The source files are in `diagrams/` and are intended to be rendered by a Mermaid-compatible tool during report production. Rendering was not performed in this environment.

## 3.8 UI wireframes

The frontend is implemented through Jinja templates and CSS, but no screenshots were captured. The following wireframes describe the implemented page organization without claiming visual evidence.

### Figure 7 — Public landing page

```text
+------------------------------------------------------------------+
| A Axiom                                      Log in  Create account|
+------------------------------------------------------------------+
| UNIVERSITY EXAMINATION PORTAL                                   |
| Assessment that keeps learning moving.                          |
| Clear portal description                                         |
| [ Get started ] [ Sign in ]                                     |
|                                                                  |
|  Stay on track       Instant results        One workspace        |
+------------------------------------------------------------------+
```

### Figure 8 — Student dashboard

```text
+---------+--------------------------------------------------------+
| Axiom   | Student workspace                         [user] [logout]|
| Overview| Good to see you.                                         |
|         | [Available] [Completed] [Recent average]                 |
|         | Available examinations                  Recent results   |
|         | Quiz card [duration] [marks] [Start exam]                 |
|         | Upcoming examinations                                      |
+---------+--------------------------------------------------------+
```

### Figure 9 — Examination interface

```text
+------------------------------------------------------------------+
| Examination title                              TIME REMAINING     |
| Question 01 / mark                                              |
| Question text                                                    |
| [A] option                                                       |
| [B] option                                                       |
| [C] option                                                       |
| [D] option                                                       |
| All changes saved                       [Submit examination]     |
| Questions: [1][2][3][4]  Answered / Unanswered                  |
+------------------------------------------------------------------+
```

### Figure 10 — Results interface

```text
+------------------------------------------------------------------+
| Examination result                         [Back to overview]     |
| Score  8 / 10     80%     Attempt submitted                     |
| [Correct] [Incorrect] [Unanswered]                               |
| Started | Deadline | Duration                                   |
+------------------------------------------------------------------+
```

## 3.9 Design principles and patterns

The design applies separation of concerns, least privilege, explicit ownership checks, and reuse of validation/authorization logic. The application factory and blueprints are patterns supplied by Flask and used directly. The request-scoped database connection is a resource-lifecycle pattern using Flask `g`. The model modules act as a lightweight repository-like boundary without an ORM. No claim is made that a formal enterprise pattern catalog was implemented.

## 3.10 Refinement toward implementation

The design was refined when implementation risks became visible. A general “timed exam” requirement became explicit timestamp columns and deadline checks. A general “role system” became current-user reloads rather than trusting a role copied into a session. A general “result” became weighted score, percentage, and a left-join breakdown. A general “secure form” became per-session CSRF validation. These refinements are documented in the refactoring and evolution material.

---

# Chapter 4 — Architecture

## 4.1 Candidate A: Flask modular monolith

Candidate A is one Flask application with an application factory, blueprints, function-oriented model modules, Jinja templates, static assets, and SQLite. It is a modular monolith: the code has boundaries, but the system is deployed as one application unit.

## 4.2 Candidate B: three-tier API/client architecture

Candidate B separates a presentation client from a Flask JSON API and a persistence tier. The API could serve a JavaScript client and later mobile clients. This architecture has clear boundaries, but it introduces API contracts, client-side state management, cross-origin/session decisions, additional testing layers, and more deployment components.

## 4.3 Evaluation

| Criterion | Modular Flask monolith | Three-tier API/client |
| --- | --- | --- |
| Maintainability | High for a small team; related route/view behavior is nearby | Higher eventual separation, but more interfaces to maintain initially |
| Simplicity | One dependency and one deployable application | More components, contracts, and configuration |
| Scalability | Appropriate for local/small use; SQLite is a limit | Better path to independent scaling after extra engineering |
| Security | Fewer trust boundaries and direct server-rendered form flow | More work for API authentication, CORS, tokens, and client leakage |
| Testability | Flask client can test integrated journeys with temp DB | API/client contract and UI tests must be coordinated |
| Development complexity | Low to moderate | Moderate to high for the project scope |
| Deployment simplicity | High | Lower; requires separate client/API concerns |

## 4.4 Architectural decision

Candidate A was selected because Axiom is a small educational system with a constrained stack and a requirement for undergraduate readability. It supports the actual roles and workflows without introducing React, a build pipeline, an ORM, or a separate API contract. The selection is not a claim that this architecture is universally superior. If Axiom later required multiple clients, high traffic, or independent teams, a three-tier boundary could become appropriate.

## 4.5 Component and request-response flow

The browser submits a form or autosave request. Flask dispatches it to the relevant blueprint. `routes/common.py` verifies the active user and role, and the global request hook verifies CSRF for POST. The route validates request-specific values and ownership, calls a model function, and commits through the request-scoped SQLite connection. The route returns a redirect, HTML template, or JSON response. Generic error handlers prevent sensitive exception details from reaching the user.

The server is authoritative in three places: availability is computed from stored quiz fields and server time; deadlines are computed from server-created attempt timestamps; grading reads correct options internally after submission. JavaScript improves navigation and displays a countdown but cannot alter stored attempt state.

## 4.6 Architecture limitations

The architecture has no production WSGI configuration, metrics, distributed session store, background scheduler, or database migration tool. The report treats these as future deployment concerns. The local architecture is suitable for the semester project’s functional scope and review requirements.

---

# Chapter 5 — Implementation

## 5.1 Development environment

The source was developed in a NixOS-controlled environment with restrictions against package installation, downloads, application execution, server startup, migrations, and test execution. The repository is a Git project with the GitHub remote `https://github.com/17sync/Axiom.git`. The final source includes instructions for a partner to create a virtual environment, install Flask, initialize SQLite, create an administrator, and run the development server. Those deployment actions are not claimed as completed.

## 5.2 Programming language and technologies

Python 3 provides the application language. Flask provides application construction, routing, sessions, Jinja rendering, and test-client support. SQLite is accessed directly through `sqlite3` to keep the data layer visible and avoid ORM complexity. HTML templates are inherited from `templates/base.html`; CSS is in `static/css/style.css`; examination behavior is in `static/js/exam.js`. Werkzeug supplies password hashing utilities through Flask’s dependency chain.

## 5.3 Project structure

`app.py` defines `create_app`, registers blueprints, injects the current user and CSRF token, and defines generic error handlers. `config.py` stores the instance database path and session settings. The `database` package manages SQLite. `models` contains data access and grading functions. `routes` contains HTTP endpoints. `templates` contains role-specific pages. `utils/validation.py` contains reusable parsing and validation. `tests` contains the unexecuted unittest suite.

## 5.4 Database implementation

The schema enables foreign keys and defines `users`, `questions`, `quizzes`, `quiz_questions`, `attempts`, and `attempt_answers`. The `users` table restricts roles to `admin`, `teacher`, and `student`. Quizzes require positive durations and nonnegative total marks. Question and answer options are restricted to `A`, `B`, `C`, and `D`. Attempt status is restricted to `in_progress`, `submitted`, and `expired`.

The request-scoped connection is created in `database/db.py`:

```python
def get_db():
    if "db" not in g:
        database = Path(current_app.config["DATABASE"])
        database.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(database)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db
```

The connection is closed by the Flask teardown hook. Database values are passed as SQL parameters throughout the model and route code.

## 5.5 Authentication and session management

Public registration validates name, email, and password and calls `models.user.create`, which stores `generate_password_hash(password)`. Login calls `authenticate`, which retrieves the case-insensitive email row and checks `check_password_hash`. On success, the route clears the previous session and stores the user ID and role. `login_required` reloads the user from SQLite and clears the session if the user is missing or inactive. The configured secret key can be supplied through `AXIOM_SECRET_KEY`; production must not use the development fallback.

The session cookie is HTTP-only and SameSite Lax. Secure cookies can be enabled with `AXIOM_SECURE_COOKIES=1` when HTTPS is used. Logout clears the session. No default account or password is stored in the repository.

## 5.6 Role-based access control

`roles_required` wraps protected views. It first uses `login_required`, then compares the role of `g.current_user` loaded from the database. This prevents a stale session role from retaining access after an administrator changes the account. A student accessing teacher/admin routes receives 403. Ownership checks are additional to role checks: a teacher can only access quizzes/questions/attempts connected to that teacher; a student can only access attempts connected to that student.

## 5.7 CSRF protection and input validation

The application’s `before_request` hook requires a token for every POST. A session token is created by `csrf_token()` and made available to templates. A small base-template script inserts the token into ordinary POST forms; `exam.js` sends it in the `X-CSRFToken` header for JSON autosave. `validate_csrf` compares token digests using `hmac.compare_digest`.

`utils/validation.py` contains `clean_text`, `valid_email`, `positive_int`, and `optional_datetime`. Admin and teacher forms use these functions. Database constraints remain a second line of defense. HTML output uses Jinja autoescaping for user-supplied fields.

## 5.8 Administrator module

The administrator dashboard calculates total users, students, teachers, and quizzes and displays recent registrations. The account form validates name, email, role, password length, and activation state. Database uniqueness errors are handled with safe messages. The administrator can view all quizzes through a read-only overview. Deletion is a POST operation and cascades according to the schema.

## 5.9 Teacher module

The teacher dashboard displays counts for owned quizzes, published quizzes, attempts, and average submitted percentage. A teacher can create and edit quizzes, including title, description, duration, marks, and availability. The question form enforces question text, four options, and one correct option. A quiz can link teacher-owned questions and assign marks; the relationship table also stores question order. Publication toggles only a quiz owned by the current teacher. Attempt lists and individual result pages apply the same ownership boundary.

## 5.10 Student module

The student dashboard separates available examinations from other published quizzes and presents recent attempt activity. The start endpoint checks publication and availability before creating an attempt. The student result endpoint checks attempt ownership and displays score, percentage, status, timing, and correct/incorrect/unanswered aggregate counts.

## 5.11 Examination engine

The examination engine is the highest-risk feature. On start, the server obtains the quiz and calls `quiz.is_available`. It searches for an existing in-progress attempt for the same student and quiz before creating another one. `attempt.create` uses the server clock to set `started_at` and adds the quiz duration to create `deadline_at`.

The active exam route checks attempt ownership and status. If the server deadline has passed, it calls `attempt.submit` before redirecting to the result. The question query returns question ID, text, options, marks, and order, but not `correct_option` by default. The student cannot obtain correct answers through the active exam template.

Answer autosave validates active ownership, deadline, selected option membership in `A/B/C/D`, integer question ID, and membership in the attempt’s quiz. It uses an SQLite upsert on `(attempt_id, question_id)`. The final submission route rejects a non-`in_progress` attempt with conflict status. Grading joins quiz questions to stored questions, compares saved options to correct options, sums marks, calculates percentage, and writes `submitted` or `expired` status.

The core grading logic is:

```python
score = sum(
    row["marks"]
    for row in questions
    if answers.get(row["question_id"]) == row["correct_option"]
)
total = sum(row["marks"] for row in questions)
percentage = (score / total * 100) if total else 0
```

The browser countdown uses the stored deadline value and displays a warning during the final five minutes. It submits the form when its display reaches zero, but the server still validates the deadline and performs grading.

## 5.12 Results and analytics

Student results show score, total marks, percentage, status, timestamps, duration, and aggregate correct/incorrect/unanswered counts. Teacher results show the same aggregate information for an attempt belonging to one of the teacher’s quizzes. Dashboard averages are calculated from submitted/expired attempt percentages. No fabricated charts or analytics are included.

## 5.13 Exception handling and fault tolerance

Invalid form values are caught at route boundaries and returned as safe flash messages. Missing records use 404. Unauthorized role access uses 403. Invalid CSRF/request input uses 400. A generic 500 handler returns a safe message without exposing SQL or stack traces. SQLite foreign keys and checks reject invalid states at the data layer. This is basic fault tolerance for a semester application; there is no structured production logging, alerting, retry framework, or external monitoring implemented. Flask/server logging may exist when a partner runs the app, but Axiom does not claim an application logging subsystem.

## 5.14 Screenshot placeholders

The following screenshots are required for the final academic submission but have not been captured:

| Placeholder | Required capture |
| --- | --- |
| `report/screenshots/login.png` | Login form with no private credentials visible |
| `report/screenshots/registration.png` | Student registration form |
| `report/screenshots/admin-dashboard.png` | Admin statistics and user table using safe demo data |
| `report/screenshots/teacher-dashboard.png` | Teacher quiz/question dashboard |
| `report/screenshots/student-dashboard.png` | Student available/upcoming/results view |
| `report/screenshots/quiz-creation.png` | Teacher quiz form |
| `report/screenshots/examination.png` | Active exam with safe sample questions |
| `report/screenshots/results.png` | Result summary without real student data |

These are placeholders, not evidence that screenshots exist.

---

# Chapter 6 — Refactoring, Legacy Code and Evolution

## 6.1 Code quality concerns

The early implementation was intentionally direct but contained repeated validation, large one-line route/template sections, and opportunities for inconsistent permission behavior. Static review identified that a session role could become stale, that result aggregation did not count unsaved questions, and that CSRF protection was absent. The refactoring work targeted these concerns without introducing an ORM or a new framework.

## 6.2 Code smell: repeated and weak validation

Before refactoring, registration used an inline regular expression while teacher routes stripped values and converted integers independently:

```python
if not name or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
    flash("Enter a valid name and email.", "error")
```

After refactoring, `utils/validation.py` provides bounded, reusable helpers:

```python
name = clean_text(name, max_length=120)
email = valid_email(email)
duration = positive_int(form.get("duration_minutes"), maximum=1440)
```

The improvement is consistency and a single place to maintain parsing rules. `tests/test_validation.py` is written to verify valid and invalid cases but has not been executed.

## 6.3 Code smell: stale session authorization

Before refactoring, authorization trusted a role copied at login:

```python
if session.get("role") not in roles:
    abort(403)
```

After refactoring, the decorator reloads the active database user and compares `g.current_user["role"]`. The improvement is that role or activation changes take effect on the next request. This is particularly important for administrator account management.

## 6.4 Code smell: omitted unanswered questions

Before refactoring, result breakdown began at `attempt_answers`. An answer row that never existed could not be counted as unanswered. The query now begins at the attempt’s assigned question set and left joins answer rows. This improves result correctness without changing the schema.

## 6.5 Code smell: missing cross-cutting security boundary

Before refactoring, POST routes had no common CSRF check. After refactoring, `app.py` applies a global `before_request` guard, `routes/common.py` manages session tokens, and the base template/exam JavaScript supply tokens. Cross-cutting behavior is now centralized rather than copied into every route.

## 6.6 Legacy code and salvaging

Legacy code in this context means an already-existing implementation that must be changed safely rather than discarded. The project preserved working route/model boundaries and salvaged the direct SQLite approach, existing attempt/grading flow, and base template. `utils/validation.py` is a reused module extracted from repeated route logic. Its integration demonstrates that legacy behavior can be improved incrementally while retaining the original stack and endpoints.

## 6.7 Change request and impact analysis

**Change request:** A teacher requests an individual student result page showing correct, incorrect, and unanswered counts after submission.

**Original behavior:** Teachers could view an attempt list with scores; students could view their own score. There was no teacher-specific detail route, and skipped questions were not reliably counted.

**Modification:** Add `/teacher/attempts/<int:attempt_id>`, query only attempts for quizzes owned by the current teacher, reuse `result_breakdown`, and render a teacher result template. Update the student result route to pass the same aggregate breakdown.

**Affected modules:** `routes/teacher.py`, `routes/student.py`, `models/attempt.py`, `templates/teacher/attempt_detail.html`, `templates/student/result.html`, and examination tests.

**Database impact:** No schema change. Existing joins across `attempts`, `quiz_questions`, `questions`, and `attempt_answers` provide the data.

**Risks:** A missing ownership condition could expose another teacher’s result; a wrong join could count the wrong question set; weighted marks could be confused with question counts; active exams could expose correct answers.

**Required tests:** Teacher ownership, student ownership, submitted/expired state, weighted score, unanswered count, and active HTML confidentiality.

## 6.8 Maintenance and Lehman’s Laws

Axiom will require continuing change if it becomes useful: teachers may request question import, students may request richer history, and administrators may request audit reports. Lehman’s laws of continuing change and increasing complexity apply: a system in use must evolve, and each feature can increase the difficulty of future changes. Modular blueprints, small model modules, explicit contracts, tests, traceability, and documented evolution decisions reduce the risk of uncontrolled complexity. The project should avoid freezing its current design, but it should also avoid adding architecture without a requirement that justifies it.

---

# Chapter 7 — Testing and Reviews

## 7.1 Testing objectives

Testing is intended to establish that Axiom’s core workflows behave correctly, that security boundaries are enforced, that malformed inputs do not create unsafe records, and that grading/time behavior is deterministic from server state. The test suite is written with Python’s built-in `unittest` framework and Flask’s test client. The suite uses `TemporaryDirectory` and a temporary SQLite path for each test case.

**Important status:** The tests have not been executed. Every “actual result” field in this report is therefore `NOT EXECUTED`, not `PASS`.

## 7.2 Test environment

The intended partner environment is Python 3 with Flask installed from `requirements.txt`. The test base creates a test application using `create_app(TestConfig)`, calls schema initialization against a temporary database, and deletes the temporary directory in teardown. No production `instance/axiom.sqlite3` file should be used by tests.

## 7.3 Unit testing

`tests/test_validation.py` exercises `clean_text`, `valid_email`, `positive_int`, and `optional_datetime`. These functions are small enough to test independently and provide a foundation for route input tests.

## 7.4 Integration testing

The route tests exercise registration, login, logout, role decorators, quiz creation/editing/publishing, question creation, starting attempts, answer saving, submission, deadline expiry, and result access. These are integration tests because Flask routes, model functions, session state, and a temporary SQLite schema interact.

## 7.5 System testing

The intended system-level journey is visitor → registration → login → student dashboard → available examination → autosave → submission → result. A teacher journey is login → question → quiz → assign/publish → attempt list → individual result. An administrator journey is login → user dashboard → account management → all quizzes. The written test suite covers pieces of these flows, but no executed end-to-end result is claimed.

## 7.6 Fault testing

Fault cases include missing fields, invalid email/password lengths, invalid roles, invalid durations, invalid dates, invalid options, malformed IDs, missing records, foreign questions, absent CSRF tokens, unavailable quizzes, foreign attempts, expired attempts, and repeated submissions. Generic error handlers cover bad requests and unexpected internal errors without exposing details.

## 7.7 Security testing

Security test intentions include checking that student access to teacher/admin pages returns 403, a teacher cannot access admin pages, an anonymous user is redirected, a student cannot view another student’s attempt, a foreign question cannot be saved, a missing CSRF token returns 400, correct options are absent from active exam HTML, and a second submission is rejected. These are test intentions in an unexecuted suite.

## 7.8 Test case design

| ID | Description | Preconditions | Input | Expected result | Actual result | Status |
| --- | --- | --- | --- | --- | --- | --- |
| AUTH-01 | Register student | Database initialized | Valid name/email/password | Student row created; redirect to login | NOT EXECUTED | NOT EXECUTED |
| AUTH-02 | Reject duplicate email | Existing email | Same email with different case | Form remains; duplicate message | NOT EXECUTED | NOT EXECUTED |
| AUTH-03 | Login/logout | Active user | Correct credentials then logout | Dashboard redirect then session cleared | NOT EXECUTED | NOT EXECUTED |
| AUTH-04 | Reject password | Existing user | Incorrect password | Safe error; no session | NOT EXECUTED | NOT EXECUTED |
| AUTH-05 | Protect route | No session | GET student dashboard | Redirect to login | NOT EXECUTED | NOT EXECUTED |
| AUTH-06 | CSRF | No token | POST login | 400 response | NOT EXECUTED | NOT EXECUTED |
| AUTHZ-01 | Student role boundary | Student session | GET teacher/admin | 403 responses | NOT EXECUTED | NOT EXECUTED |
| AUTHZ-02 | Teacher role boundary | Teacher session | GET admin | 403 response | NOT EXECUTED | NOT EXECUTED |
| AUTHZ-03 | Attempt ownership | Two students, one attempt | Foreign result URL | 404 response | NOT EXECUTED | NOT EXECUTED |
| QUIZ-01 | Quiz lifecycle | Teacher session | Valid create/edit/publish forms | Quiz state changes | NOT EXECUTED | NOT EXECUTED |
| QUIZ-02 | Invalid quiz | Teacher session | Empty title/negative duration | Validation message; no invalid row | NOT EXECUTED | NOT EXECUTED |
| QUIZ-03 | Question validation | Teacher session | Missing option/invalid correct option | Form remains; no invalid row | NOT EXECUTED | NOT EXECUTED |
| EXAM-01 | Start available quiz | Student, published available quiz | POST start with CSRF | In-progress attempt and redirect | NOT EXECUTED | NOT EXECUTED |
| EXAM-02 | Save valid answer | Owned active attempt | Valid question and A–D option | JSON saved response | NOT EXECUTED | NOT EXECUTED |
| EXAM-03 | Reject foreign answer | Owned active attempt | Question not in quiz | 400 response | NOT EXECUTED | NOT EXECUTED |
| EXAM-04 | Grade | Answered active attempt | Correct option then submit | Weighted score and percentage stored | NOT EXECUTED | NOT EXECUTED |
| EXAM-05 | Deadline | Expired attempt | GET/submit after deadline | Expired status and result redirect | NOT EXECUTED | NOT EXECUTED |
| EXAM-06 | Repeat submit | Submitted attempt | Second POST submit | 409 response; no mutation | NOT EXECUTED | NOT EXECUTED |
| EXAM-07 | Confidentiality | Active attempt | GET exam HTML | No `correct_option` or answer key | NOT EXECUTED | NOT EXECUTED |
| FAULT-01 | Missing record | Authenticated role | Invalid integer ID | 404 or safe error | NOT EXECUTED | NOT EXECUTED |
| FAULT-02 | Availability | Student and unpublished quiz | POST start | 404 response; no attempt | NOT EXECUTED | NOT EXECUTED |

## 7.9 Test data

Tests use synthetic names and `example.edu` addresses. Passwords appear only as test values in test code and are not demo credentials. The repository contains no generated production database and no real user data.

## 7.10 Defect reporting

| Field | Format |
| --- | --- |
| Identifier | `DEF-###` |
| Related test | Test case ID |
| Severity | Critical / High / Medium / Low |
| Observed behavior | Reproducible description |
| Expected behavior | Requirement-based expectation |
| Affected file | Repository path |
| Status | Open / In progress / Fixed / Deferred |

## 7.11 Reviews, inspections, and walkthroughs

`reviews/personal-review.md`, `reviews/peer-review.md`, and `reviews/checklist.md` are templates awaiting human completion. The repository does not claim that either group member completed a review. A recommended walkthrough should trace the student exam path from `routes/quiz.py` to `models/attempt.py` and `database/schema.sql`, then trace ownership and correct-answer confidentiality. A recommended peer inspection should review the requirements matrix, route references, SQL parameters, CSRF flow, and test isolation.

## 7.12 Defect summary

No executed test run or verified defect log is available. Stage 3 static review identified and addressed validation duplication, stale role authorization, missing CSRF protection, repeat submission handling, deadline boundary handling, and unanswered-question aggregation. These are implementation changes, not a claim that an external review or test run passed.

---

# Chapter 8 — Configuration, Release and Deployment

## 8.1 Software configuration management

Axiom is managed in Git and hosted at [https://github.com/17sync/Axiom](https://github.com/17sync/Axiom). The repository uses a `main` branch. Runtime database files, virtual environments, `.env`, Python caches, and operating-system metadata are ignored. Source changes, documentation, diagrams, tests, and reviews are committed; generated runtime state is not.

## 8.2 Branching and commit practices

The project stages were committed incrementally to `main`, with commits representing foundation/backend, frontend, security/testing/documentation, and final project documentation. Future work should use short-lived feature branches or clearly scoped commits if multiple contributors work simultaneously. Each commit should describe the change, avoid credentials, and be followed by a static review and clean status check.

## 8.3 Change control and version management

The application has no formal semantic release version in source. A future release should tag a reviewed commit after the test suite is executed, screenshots are captured, deployment is verified, and group contributions are confirmed. Change requests should record affected routes, models, templates, schema impact, security impact, tests, and rollback/backup considerations.

## 8.4 Release notes

### Foundation release

Created Flask application factory, configuration, SQLite schema, models, blueprints, authentication, role workflows, examination engine, initial templates, and requirements.

### Frontend release

Added shared navigation/sidebar/footer, responsive dashboards/forms, examination UI, countdown display, autosave interaction, result views, and teacher attempt detail.

### Quality release

Added reusable validation, CSRF enforcement, current-role checks, safe error handling, duplicate submission prevention, result-breakdown refinement, unittest files, refactoring/evolution records, and review templates.

### Documentation release

Added comprehensive project documentation, requirements traceability, architecture comparison, design/database/deployment documents, Mermaid diagrams, README.txt, and packaging guidance.

These release descriptions summarize repository changes; they do not claim runtime validation.

## 8.5 Deployment architecture

The documented deployment consists of a Python environment, Flask application, local SQLite file under `instance/`, and a browser. For a real deployment, Flask should run behind an appropriate WSGI server and HTTPS reverse proxy. The repository does not include a production server configuration, cloud infrastructure, monitoring, or a completed deployment.

## 8.6 Installation and database initialization

The partner should clone the repository, create `.venv`, activate it, install `requirements.txt`, set a strong `AXIOM_SECRET_KEY`, run `flask --app app init-db`, use `flask --app app shell` to call `models.user.create` for an administrator, and run `flask --app app run --debug` locally. These are instructions only and are repeated in Appendix I and `docs/deployment.md`.

## 8.7 Backup and restoration

The runtime SQLite database is `instance/axiom.sqlite3` and is ignored by Git. A backup should be made only after writes are stopped, stored securely, and tested through a documented restore procedure. Credentials and student data must not enter the repository. A production deployment should add encryption, retention, scheduled backups, and restoration verification.

## 8.8 Distribution and packaging

The planned archive structure is `Axiom_Submission/report`, `source`, `database`, `diagrams`, `tests`, `deployment`, `reviews`, and `README.txt`. The repository’s source remains the source of truth. The database package should contain `schema.sql` and safe sample-data instructions, not a generated database. The final packaging plan is in `docs/submission-structure.md`.

---

# Chapter 9 — Conclusion

## 9.1 Project summary

Axiom implements a focused online examination and quiz portal for a university semester project. It combines role-based account governance, teacher assessment authoring, student examination delivery, server-authoritative timing, answer autosave, automatic grading, and result review in a small Flask/SQLite application.

## 9.2 Objectives achieved in source

The repository contains the planned three-role workflow, normalized schema, application factory, route blueprints, templates, responsive frontend, validation utility, CSRF protection, ownership checks, examination deadlines, grading, test files, documentation, diagrams, and deployment instructions. These are source-level achievements. Testing, deployment, screenshots, human reviews, and contribution confirmation remain explicitly incomplete.

## 9.3 Technical outcomes

The project demonstrates that a small stack can support a complete request lifecycle without hiding the database behind an ORM. It demonstrates why server state must control deadlines and scores, why role checks need current database state, why a normalized relationship table is useful for weighted questions, and how cross-cutting security can be centralized. The project also demonstrates a realistic progression from direct implementation to refactoring and documentation.

## 9.4 Challenges

The main challenges were keeping examination authority on the server while still providing a responsive browser experience, enforcing ownership across multiple role routes, keeping schema relationships consistent, and documenting only what can be evidenced. The minimal stack reduced dependencies but required explicit handling of validation, CSRF, sessions, and SQLite lifecycle.

## 9.5 Limitations and future improvements

MCQ-only grading, local SQLite, request-triggered expiry, absent migration framework, no production deployment, no completed test execution, and absent screenshots limit the current submission. Future work should add richer question types, pagination, audit logs, rate limiting, a migration strategy, production database support, scheduled expiry, browser/system tests, accessibility validation, and deployment automation.

## 9.6 Final conclusion

Axiom is a coherent semester-scale construction project with a documented architecture, working-source implementation, security-focused refinement, written test coverage, and an honest account of incomplete validation activities. The next responsible step is not to claim production readiness, but to have the group confirm contributions and reviews, install the documented dependency in an approved environment, execute the isolated tests, capture safe screenshots, render the final report, and record the actual results before submission.

---

# References

The following references are selected for the technologies and software engineering concepts used in the project. Access dates should be added by the group when the final report is prepared.

[1] Pallets Projects, “Flask Documentation,” [Online]. Available: https://flask.palletsprojects.com/  
[2] Python Software Foundation, “Python 3 Documentation,” [Online]. Available: https://docs.python.org/3/  
[3] Python Software Foundation, “`sqlite3` — DB-API 2.0 interface for SQLite,” [Online]. Available: https://docs.python.org/3/library/sqlite3.html  
[4] SQLite Consortium, “SQLite Documentation,” [Online]. Available: https://www.sqlite.org/docs.html  
[5] Pallets Projects, “Werkzeug Documentation — Security Helpers,” [Online]. Available: https://werkzeug.palletsprojects.com/  
[6] World Wide Web Consortium, “HTML Standard,” [Online]. Available: https://html.spec.whatwg.org/  
[7] World Wide Web Consortium, “CSS Snapshot,” [Online]. Available: https://www.w3.org/TR/css/  
[8] ECMA International, “ECMAScript® Language Specification,” [Online]. Available: https://tc39.es/ecma262/  
[9] I. Jacobson, G. Booch, and J. Rumbaugh, *The Unified Software Development Process*, Addison-Wesley, 1999.  
[10] R. S. Pressman and B. R. Maxim, *Software Engineering: A Practitioner’s Approach*, 9th ed., McGraw-Hill, 2019.  
[11] I. Sommerville, *Software Engineering*, 10th ed., Pearson, 2015.  
[12] M. Fowler, *Refactoring: Improving the Design of Existing Code*, 2nd ed., Addison-Wesley, 2018.  
[13] B. W. Boehm, “A spiral model of software development and enhancement,” *Computer*, vol. 21, no. 5, pp. 61–72, 1988.  
[14] M. M. Lehman, “Programs, life cycles, and laws of software evolution,” *Proceedings of the IEEE*, vol. 68, no. 9, pp. 1060–1076, 1980.  
[15] M. M. Lehman and J. F. Ramil, “Rules and tools for software evolution planning and management,” *Annals of Software Engineering*, vol. 11, pp. 15–44, 2001.  
[16] OWASP Foundation, “OWASP Cheat Sheet Series,” [Online]. Available: https://cheatsheetseries.owasp.org/  
[17] Mermaid, “Mermaid User Guide,” [Online]. Available: https://mermaid.js.org/intro/  

---

# Appendix A — Functional Requirements

This appendix repeats the functional requirement baseline for review and submission traceability.

| ID | Requirement | Source implementation |
| --- | --- | --- |
| FR-01 | Public student registration | `routes/auth.py::register`, `models/user.py::create` |
| FR-02 | Hashed-password authentication | `models/user.py::authenticate` |
| FR-03 | Logout/session clear | `routes/auth.py::logout` |
| FR-04 | Active-user role protection | `routes/common.py` |
| FR-05 | Admin statistics/users | `routes/admin.py::dashboard` |
| FR-06 | Admin account actions | `routes/admin.py` |
| FR-07 | Admin quiz listing | `routes/admin.py::quizzes` |
| FR-08 | Teacher quiz metadata | `routes/teacher.py`, `models/quiz.py` |
| FR-09 | Teacher MCQs | `routes/teacher.py`, `models/question.py` |
| FR-10 | Question assignment/marks | `models/quiz.py::link_question` |
| FR-11 | Publish toggle | `routes/teacher.py::publish_quiz` |
| FR-12 | Student quiz views | `routes/student.py::dashboard` |
| FR-13 | Availability check | `routes/quiz.py::start`, `models/quiz.py::is_available` |
| FR-14 | Server timestamps | `models/attempt.py::create` |
| FR-15 | Answer autosave | `routes/quiz.py::save_answer` |
| FR-16 | Grading and percentage | `models/attempt.py::submit` |
| FR-17 | Ownership/deadline/repeat controls | `routes/quiz.py`, `routes/common.py` |
| FR-18 | Student/teacher results | `routes/student.py`, `routes/teacher.py` |

---

# Appendix B — Detailed Use Cases

## B.1 Account registration and login

**Primary actor:** Visitor.  
**Goal:** Obtain a student session.  
**Trigger:** Visitor opens `/register`.  
**Preconditions:** Application and database are available.  
**Main success scenario:** Render form → submit CSRF-protected POST → clean name → validate email → validate password length → check duplicate → hash and insert student → redirect to login → authenticate → clear session → save user ID/role → redirect to student dashboard.  
**Extensions:** Invalid field; duplicate email; invalid credentials; inactive account; missing CSRF.  
**Postcondition:** A valid session exists only after successful hash verification.

## B.2 Teacher quiz lifecycle

**Primary actor:** Teacher.  
**Goal:** Publish a quiz for students.  
**Main success scenario:** Open new quiz → submit metadata → create draft → create four-option questions → assign teacher-owned questions and marks → edit dates/duration → publish owned quiz.  
**Extensions:** Invalid date order, negative duration/marks, invalid option, non-owned record, invalid CSRF.  
**Postcondition:** Quiz is stored with publication state and relationships.

## B.3 Student examination

**Primary actor:** Student.  
**Goal:** Complete a timed MCQ attempt.  
**Main success scenario:** View available quiz → start → server creates attempt/deadline → render safe question payload → autosave choices → submit → grade → show result.  
**Extensions:** Existing in-progress attempt; deadline; foreign question; invalid option; second submit; missing record.  
**Postcondition:** Attempt is `submitted` or `expired`; score and percentage are stored.

## B.4 Administrator account management

**Primary actor:** Administrator.  
**Goal:** Govern accounts and roles.  
**Main success scenario:** Open admin dashboard → view counts/users → create/edit account → choose role and activation → save validated values → view updated list.  
**Extensions:** Duplicate email, invalid role, inactive admin, unauthorized role, missing ID.  
**Postcondition:** User record reflects authorized change or remains unchanged on validation failure.

---

# Appendix C — Requirements Traceability Matrix

| Requirement | Route/model/schema | Template/UI | Test/document |
| --- | --- | --- | --- |
| FR-01 | `routes/auth.py`, `models/user.py` | `templates/auth/register.html` | `test_authentication.py`, requirements docs |
| FR-02–04 | `models/user.py`, `routes/common.py`, `app.py` | base/auth templates | authentication/authorization tests |
| FR-05–07 | `routes/admin.py` | admin templates | authorization tests, project docs |
| FR-08–11 | `routes/teacher.py`, `models/quiz.py`, `models/question.py` | teacher templates | quiz tests, database docs |
| FR-12–13 | `routes/student.py`, `routes/quiz.py`, `models/quiz.py` | student templates | examination tests |
| FR-14–17 | `models/attempt.py`, `routes/quiz.py`, schema | exam/result templates, exam.js | examination tests, security sections |
| FR-18 | student/teacher routes/models | result templates | evolution/refactoring docs |
| NFR-01–02 | `requirements.txt`, repository | all | README/architecture |
| NFR-03–04 | models, schema, app CSRF hook | forms/exam.js | authentication/security tests |
| NFR-05 | static CSS/templates | responsive layout | frontend inspection |
| NFR-06–08 | app handlers, schema, validation | error template | fault tests/docs |

---

# Appendix D — Database Schema

The source of truth is `database/schema.sql`. The following is a readable summary; the partner should include the source file in the final submission’s database package.

```sql
users(id PK, full_name, email UNIQUE, password_hash, role, is_active, created_at)
questions(id PK, teacher_id FK users.id, question_text,
          option_a, option_b, option_c, option_d, correct_option, created_at)
quizzes(id PK, teacher_id FK users.id, title, description,
        duration_minutes, total_marks, available_from, available_until,
        is_published, created_at)
quiz_questions(quiz_id PK/FK quizzes.id, question_id PK/FK questions.id,
               marks, question_order)
attempts(id PK, quiz_id FK quizzes.id, student_id FK users.id,
         started_at, deadline_at, submitted_at, status, score, percentage)
attempt_answers(attempt_id PK/FK attempts.id,
                question_id PK/FK questions.id, selected_option, answered_at)
```

The schema includes `CHECK` constraints for role/status/options/positive numeric values, a case-insensitive unique email, foreign-key cascade behavior, and indexes for role, ownership, availability, student attempts, and quiz attempts.

---

# Appendix E — UML and ER Diagrams

The report diagrams are maintained as Mermaid source files:

1. `diagrams/use-case.md` — actors and use cases.
2. `diagrams/class-diagram.md` — actual module-oriented design and `Config`.
3. `diagrams/exam-sequence.md` — student exam request sequence.
4. `diagrams/exam-activity.md` — validation, deadline, grading activity.
5. `diagrams/entity-relationship.md` — actual SQLite entities and relationships.
6. `diagrams/system-architecture.md` — high-level components.

They should be rendered by the partner during final report generation. Rendering has not been performed here.

---

# Appendix F — Test Cases

The test source files are under `tests/`. The following compact index is the submission checklist. All statuses are `NOT EXECUTED`.

| ID | Test source | Expected result | Actual result | Status |
| --- | --- | --- | --- | --- |
| AUTH-01–06 | `test_authentication.py` | Registration, duplicate handling, login/logout, protected route, CSRF | NOT EXECUTED | NOT EXECUTED |
| AUTHZ-01–03 | `test_authorization.py` | Role boundaries and attempt ownership | NOT EXECUTED | NOT EXECUTED |
| QUIZ-01–03 | `test_quizzes.py` | Quiz lifecycle, question validation, malformed ID | NOT EXECUTED | NOT EXECUTED |
| EXAM-01–07 | `test_examinations.py` | Start, autosave, invalid answer, grading, deadline, repeat, confidentiality, availability | NOT EXECUTED | NOT EXECUTED |
| FAULT-01 | `test_validation.py` | Utility validation behavior | NOT EXECUTED | NOT EXECUTED |

Partner execution command:

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
```

---

# Appendix G — Review Checklists

The repository provides three honest review files: `reviews/personal-review.md`, `reviews/peer-review.md`, and `reviews/checklist.md`. They contain reviewer/date/module/issue/severity/correction/status fields. They are templates awaiting completion and must not be presented as completed inspections without the group’s confirmation.

Recommended checklist:

| Review item | Evidence to inspect | Status |
| --- | --- | --- |
| Password/session handling | `models/user.py`, `routes/common.py`, `config.py` | Awaiting human review |
| CSRF and state-changing requests | `app.py`, `templates/base.html`, `static/js/exam.js` | Awaiting human review |
| Role and attempt ownership | all protected routes | Awaiting human review |
| SQL and constraints | `database/schema.sql`, models | Awaiting human review |
| Validation/error paths | `utils/validation.py`, routes, `app.py` | Awaiting human review |
| Endpoint/template consistency | templates and `url_for` calls | Awaiting human review |
| Test isolation | `tests/test_base.py` | Awaiting human review |

---

# Appendix H — User Manual

## H.1 Student

1. Open the portal and choose **Create account**.
2. Register with a name, university email, and password of at least eight characters.
3. Log in. The dashboard displays available examinations, upcoming items, and recent results.
4. Choose **Start exam** for an eligible published quiz.
5. Select options. The browser sends each selection to the server for autosave.
6. Use the question panel to move between questions and review answered/unanswered indicators.
7. Submit before the countdown reaches zero. The server decides whether the attempt is submitted or expired.
8. Open the result page to see score, percentage, and aggregate counts.

## H.2 Teacher

1. Have an administrator create or assign a teacher account.
2. Log in to the teacher dashboard.
3. Create questions with text, four options, and a correct option.
4. Create a quiz with title, description, duration, and availability.
5. Assign question rows and marks from the question bank.
6. Publish the quiz when it is ready. Unpublish it to make it unavailable.
7. Open **Results** to view attempts for an owned quiz and inspect an individual result.

## H.3 Administrator

1. Create the first administrator through the documented Flask shell instruction.
2. Log in to view platform counts and users.
3. Add or edit accounts, assign student/teacher/admin roles, and control activation.
4. Use the all-quizzes view to monitor platform content.
5. Keep the secret key private and do not commit the database or credentials.

---

# Appendix I — Installation and Deployment Guide

```bash
git clone https://github.com/17sync/Axiom.git
cd Axiom
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export AXIOM_SECRET_KEY="long-private-random-value"
flask --app app init-db
flask --app app shell
```

In the Flask shell:

```python
from models.user import create
create("Axiom Administrator", "admin@example.edu", "strong-local-password", "admin")
```

Then run locally:

```bash
flask --app app run --debug
```

For a real deployment, use HTTPS, secure cookies, a strong secret, an appropriate WSGI server, protected backups, and a reviewed operational environment. No deployment has been performed for this report. Do not run database initialization against an existing production database without a backup and an approved change procedure.

---

# Appendix J — Sample Data and Demonstration Accounts

No sample database, default account, or password is included. This prevents credentials and personal data from being accidentally distributed. For a controlled local demonstration, the partner may use synthetic values such as:

```text
Administrator: admin@example.edu / [private local password]
Teacher:       teacher@example.edu / [private local password]
Student:       student@example.edu / [private local password]
```

These are placeholders, not configured accounts. Create the administrator through the Flask shell, create the teacher through the administrator dashboard, and register the student through the public registration form. Replace all placeholder values before any demonstration and never commit passwords or generated `instance/axiom.sqlite3`.

---

# Report completion and pending academic inputs

Before final submission, the group should:

1. Fill institution, instructor, and submission date.
2. Confirm the contribution table and complete personal/peer review documents.
3. Install dependencies in an approved environment and execute the written tests.
4. Record actual test results and defects without changing `NOT EXECUTED` to `PASS` without evidence.
5. Create safe screenshots and insert them at the marked locations.
6. Render Mermaid diagrams and verify captions, numbering, and references.
7. Generate DOCX and PDF from this source and check that both have identical content, A4 pages, black-and-white general formatting, page numbers, and a final page count between 50 and 60.
8. Add a group-approved license if required.

