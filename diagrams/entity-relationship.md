# Axiom entity relationship diagram

```mermaid
erDiagram
    USERS ||--o{ QUESTIONS : owns
    USERS ||--o{ QUIZZES : creates
    USERS ||--o{ ATTEMPTS : makes
    QUIZZES ||--o{ QUIZ_QUESTIONS : contains
    QUESTIONS ||--o{ QUIZ_QUESTIONS : assigned_to
    QUIZZES ||--o{ ATTEMPTS : receives
    ATTEMPTS ||--o{ ATTEMPT_ANSWERS : stores
    QUESTIONS ||--o{ ATTEMPT_ANSWERS : answers

    USERS {
        INTEGER id PK
        TEXT full_name
        TEXT email UK
        TEXT password_hash
        TEXT role
        INTEGER is_active
        TEXT created_at
    }
    QUESTIONS {
        INTEGER id PK
        INTEGER teacher_id FK
        TEXT question_text
        TEXT option_a
        TEXT option_b
        TEXT option_c
        TEXT option_d
        TEXT correct_option
    }
    QUIZZES {
        INTEGER id PK
        INTEGER teacher_id FK
        TEXT title
        INTEGER duration_minutes
        INTEGER total_marks
        TEXT available_from
        TEXT available_until
        INTEGER is_published
    }
    QUIZ_QUESTIONS {
        INTEGER quiz_id PK, FK
        INTEGER question_id PK, FK
        INTEGER marks
        INTEGER question_order
    }
    ATTEMPTS {
        INTEGER id PK
        INTEGER quiz_id FK
        INTEGER student_id FK
        TEXT started_at
        TEXT deadline_at
        TEXT submitted_at
        TEXT status
        INTEGER score
        REAL percentage
    }
    ATTEMPT_ANSWERS {
        INTEGER attempt_id PK, FK
        INTEGER question_id PK, FK
        TEXT selected_option
        TEXT answered_at
    }
```

