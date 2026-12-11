# Student taking an examination — sequence diagram

```mermaid
sequenceDiagram
    actor Student
    participant Browser
    participant QuizRoute as routes/quiz.py
    participant AttemptModel as models/attempt.py
    participant QuizModel as models/quiz.py
    participant SQLite

    Student->>Browser: Click Start examination
    Browser->>QuizRoute: POST /quiz/{quiz_id}/start + CSRF token
    QuizRoute->>QuizModel: get(quiz_id), is_available(quiz)
    QuizModel->>SQLite: SELECT published/availability metadata
    SQLite-->>QuizModel: Quiz row
    QuizRoute->>AttemptModel: create(quiz_id, student_id, duration)
    AttemptModel->>SQLite: INSERT started_at and deadline_at
    SQLite-->>AttemptModel: Attempt id
    QuizRoute-->>Browser: Redirect to /quiz/attempts/{id}
    Browser->>QuizRoute: GET attempt page
    QuizRoute->>AttemptModel: get(id), ownership/deadline check
    QuizRoute->>QuizModel: list_questions(quiz_id)
    QuizModel->>SQLite: SELECT question text/options without correct_option
    SQLite-->>Browser: Render active exam
    Student->>Browser: Select an option
    Browser->>QuizRoute: POST /quiz/attempts/{id}/answers + CSRF header
    QuizRoute->>AttemptModel: validate owner, deadline, question membership
    AttemptModel->>SQLite: UPSERT attempt_answers
    SQLite-->>Browser: JSON saved response
    Student->>Browser: Submit examination
    Browser->>QuizRoute: POST /quiz/attempts/{id}/submit
    QuizRoute->>AttemptModel: submit(id)
    AttemptModel->>SQLite: Read answers and correct options; calculate score
    AttemptModel->>SQLite: UPDATE status, score, percentage
    QuizRoute-->>Browser: Redirect to result page
```

