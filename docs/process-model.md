# Development process model

## Selected model: iterative and incremental development

Axiom is best described as an iterative/incremental process. The work was divided into usable stages: project foundation/backend, frontend integration, security/testing/refactoring, and final documentation. Each increment builds on the previous repository state and produces a reviewable slice of the system.

## Why this model fits

- Requirements were broad enough to benefit from early decomposition.
- The frontend needed to be shaped around existing backend routes.
- Examination timing and authorization required repeated review as features were connected.
- Documentation and tests could evolve with the implementation instead of being postponed entirely.
- A small two-person team can review a focused increment more effectively than a large waterfall handoff.

## Team roles

The proposed contribution split is recorded in the README and requires confirmation by the members. One stream focuses on application/database/backend concerns; the other focuses on interface/documentation/review concerns. Both members should review integration points and update the contribution record honestly.

## Process definition

1. Inspect the current repository and constraints.
2. Convert requirements into modules, routes, tables, templates, and documentation.
3. Implement a small coherent increment.
4. Perform static review of references, ownership, validation, and data flow.
5. Add or update tests without claiming execution when execution is unavailable.
6. Document decisions, limitations, and remaining work.
7. Commit and push the increment for shared visibility.

## Possible improvements

Future iterations should add issue tracking, acceptance criteria per requirement, scheduled peer review, coverage reports, a migration plan, and a CI job that runs the unittest suite in a controlled environment. A short definition-of-done checklist should include security review, tests, documentation, and a clean Git status.

