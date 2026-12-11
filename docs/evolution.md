# Axiom software evolution

## Change request

The university requests that a teacher be able to review an individual student’s result after a quiz is submitted, including correct, incorrect, and unanswered counts.

## Original requirement

The first version listed attempts and scores for a quiz and showed a student’s own score. It did not provide a teacher-facing individual result view or a reliable skipped-question count.

## Proposed modification

Add a teacher attempt-detail route, reuse the grading breakdown query, and expose only aggregate result data after submission. Keep answer correctness out of the active student exam response.

## Affected modules

- `routes/teacher.py`: ownership-checked attempt-detail endpoint.
- `routes/student.py`: student result breakdown.
- `models/attempt.py`: shared breakdown query.
- `templates/teacher/attempt_detail.html` and `templates/student/result.html`: result views.
- `tests/test_examinations.py`: grading and access coverage.

## Database impact

No schema migration is needed. Existing `attempts`, `attempt_answers`, `quiz_questions`, and `questions` tables already contain the required information. The query uses their foreign-key relationships.

## Risks and tests

Risks include exposing results for another teacher’s quiz, counting weighted questions incorrectly, or revealing correct answers while an attempt is active. Tests must verify attempt ownership, weighted score calculation, unanswered counts, and active-exam response fields.

## Maintenance considerations

Keep result aggregation in the model layer rather than duplicating SQL in templates or routes. If partial-credit question types are introduced later, the score query and result contract should evolve together and receive migration and regression coverage.

## Lehman’s Laws

Axiom is a living semester project: as users request richer question types, reports, and workflows, its complexity and change surface will grow. Lehman’s laws of continuing change and increasing complexity apply directly: useful software must keep adapting, while each new feature can make the system harder to understand. Small cohesive utilities, explicit ownership checks, documented evolution decisions, and regression tests help control that growth without freezing the design.

