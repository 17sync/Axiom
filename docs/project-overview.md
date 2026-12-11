# Project overview

## Problem statement

University quiz workflows often rely on disconnected documents, manual timing, and manual marking. Axiom provides one small portal for assessment authoring, timed delivery, answer storage, grading, and result review.

## Scope

In scope are student registration/login, administrator account management, teacher-owned MCQ quiz authoring, publication and availability windows, server-timed student attempts, answer autosave, automatic grading, result history, role authorization, and review/test documentation.

Out of scope are payment, proctoring, essay marking, mobile-native applications, external identity providers, email delivery, and multi-server production deployment.

## Objectives

1. Build a comprehensible Flask/SQLite portal with minimal dependencies.
2. Keep timing, authorization, and grading authoritative on the server.
3. Demonstrate normalized relational design and modular Python organization.
4. Provide a responsive, usable interface for the three roles.
5. Provide a documented basis for future testing, maintenance, and evolution.

## Stakeholders

| Stakeholder | Interest |
| --- | --- |
| Students | Fair examination timing, simple answer entry, reliable results |
| Teachers | Efficient question/quiz authoring and performance review |
| Administrators | Account governance, role assignment, platform visibility |
| Semester project team | Understandable code, evidence of process, security, and testing |
| University/instructor | A demonstrable construction and development artifact |

## Limitations

Axiom is an educational project with local SQLite storage and MCQ-only grading. It has no production deployment record, background expiry worker, migration framework, proctoring, advanced analytics, or completed test execution record. These limitations are intentionally documented rather than presented as completed capabilities.

