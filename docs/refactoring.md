# Axiom refactoring record

This document records actual refactoring performed during Stage 3. The examples are based on the code in this repository; they are not hypothetical exercises.

## 1. Duplicated and weak request validation

Before, registration performed an inline regular-expression check while teacher routes separately stripped fields and converted integers:

```python
if not name or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
    flash("Enter a valid name and email.", "error")
```

After, the reusable [`utils/validation.py`](../utils/validation.py) module centralizes bounded text, email, integer, and datetime validation:

```python
name = clean_text(name, max_length=120)
email = valid_email(email)
```

This gives routes consistent length limits, normalization, and exception behavior. `tests/test_validation.py` verifies valid values and malformed input.

## 2. Authorization depended on a stale session role

Before, `roles_required` trusted the role copied into the session during login:

```python
if session.get("role") not in roles:
    abort(403)
```

After, `login_required` reloads the active user and stores it in `g.current_user`; role checks use the current database value:

```python
if g.current_user["role"] not in roles:
    abort(403)
```

This means an administrator changing a user’s role or active state takes effect on the next request. `tests/test_authorization.py` covers role boundaries.

## 3. Exam result aggregation omitted skipped questions

Before, `result_breakdown` started from `attempt_answers`, so a question never saved by the browser could not be counted as unanswered.

After, the query starts with the attempt’s `quiz_questions` and left joins answers:

```sql
FROM attempts a
JOIN quiz_questions qq ON qq.quiz_id = a.quiz_id
LEFT JOIN attempt_answers aa
  ON aa.attempt_id = a.id AND aa.question_id = q.id
```

The result now distinguishes correct, incorrect, and unanswered questions even when no autosave request was received. Examination tests cover grading and deadline behavior.

## Reused/salvaged module

`utils/validation.py` is a small reusable module salvaged from the repeated route-level validation logic. It is integrated by authentication and can be used by future admin/teacher forms without adding a dependency or framework abstraction.

