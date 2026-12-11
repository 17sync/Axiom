# Axiom testing strategy

Tests are written with Python’s built-in `unittest` framework and use Flask’s test client. Each `AxiomTestCase` creates a `TemporaryDirectory`, points configuration at a temporary SQLite file, initializes the schema for that test, and removes the directory during teardown. The production database is never used by the suite.

## Test levels

- Unit: `tests/test_validation.py` checks reusable input-validation behavior.
- Integration: authentication, role decorators, route/model interactions, answer saving, grading, and deadline submission are covered by the Flask client tests.
- System: the route tests exercise complete user journeys from login through quiz submission and result display.
- Fault testing: malformed fields, invalid IDs, foreign questions, invalid options, missing records, and duplicate submission paths are represented.

## Test case index

| ID | Area | Expected result |
| --- | --- | --- |
| AUTH-01 | Registration | Valid data creates a student account |
| AUTH-02 | Duplicate email | Existing email is rejected |
| AUTH-03 | Login/logout | Valid login creates a session; logout clears access |
| AUTH-04 | Password | Incorrect password is rejected |
| AUTH-05 | Protected route | Anonymous access redirects to login |
| AUTHZ-01 | Roles | Student cannot access teacher/admin pages |
| AUTHZ-02 | Roles | Teacher cannot access admin pages |
| AUTHZ-03 | Ownership | Student cannot view another student’s attempt |
| QUIZ-01 | Quiz lifecycle | Teacher can create, edit, and publish a quiz |
| QUIZ-02 | Questions | Valid MCQ saves; invalid fields are rejected |
| QUIZ-03 | Validation | Invalid duration/title is rejected |
| EXAM-01 | Start/autosave | Available student can start and save an answer |
| EXAM-02 | Answer validation | Invalid option/question is rejected |
| EXAM-03 | Grading | Correct weighted answer produces the expected score |
| EXAM-04 | Deadline | Expired attempt becomes expired/submitted automatically |
| EXAM-05 | Repeat submission | Completed attempt cannot be submitted again |
| EXAM-06 | Confidentiality | Active exam HTML does not expose `correct_option` |
| FAULT-01 | Utilities | Malformed email, integer, text, and datetime raise validation errors |

## Defect tracking format

Record defects as: `DEF-### | Test ID | severity | observed behavior | expected behavior | affected file | status`. Severity should be Critical, High, Medium, or Low. Status should be Open, In progress, Fixed, or Deferred.

## Partner execution instructions

After installing the single dependency from `requirements.txt`, run the suite from the repository root with:

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
```

Do not treat this document as evidence that the tests have passed. They were created and statically reviewed in this stage but intentionally not executed.

