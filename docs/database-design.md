# Database design

SQLite schema source: [`database/schema.sql`](../database/schema.sql). The application enables foreign keys for every request-scoped connection.

## Entities and attributes

| Entity | Primary key | Important attributes | Foreign keys |
| --- | --- | --- | --- |
| `users` | `id` | `full_name`, unique `email`, `password_hash`, `role`, `is_active`, `created_at` | — |
| `questions` | `id` | `teacher_id`, `question_text`, `option_a`–`option_d`, `correct_option`, `created_at` | `teacher_id → users.id` |
| `quizzes` | `id` | `teacher_id`, `title`, `description`, `duration_minutes`, `total_marks`, availability, `is_published` | `teacher_id → users.id` |
| `quiz_questions` | `(quiz_id, question_id)` | `marks`, `question_order` | `quiz_id → quizzes.id`, `question_id → questions.id` |
| `attempts` | `id` | `quiz_id`, `student_id`, `started_at`, `deadline_at`, `submitted_at`, `status`, `score`, `percentage` | `quiz_id → quizzes.id`, `student_id → users.id` |
| `attempt_answers` | `(attempt_id, question_id)` | `selected_option`, `answered_at` | `attempt_id → attempts.id`, `question_id → questions.id` |

## Relationships

- One user can own many questions and quizzes when the role is teacher.
- One quiz has many questions through `quiz_questions`; one question can be reused by multiple owned quizzes.
- One student can have many attempts; each attempt belongs to one quiz.
- One attempt has zero or more saved answers; unanswered questions are represented by the absence of an answer row during result aggregation.
- Deleting a parent cascades to dependent rows according to the schema’s foreign keys.

## Constraints and indexes

Role, account state, publication state, attempt status, correct option, selected option, positive durations/marks, and availability ordering have `CHECK` constraints. Emails are unique case-insensitively. Indexes support role lookup, quiz ownership/availability, question ownership, and attempt lookup by student or quiz.

The repository contains schema instructions, not a generated production database or sample credentials.

