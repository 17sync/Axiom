# Final submission packaging plan

The application remains in the main repository. The following is a packaging plan for a later `Axiom_Submission/` archive; it does not require copying source files during normal development.

```text
Axiom_Submission/
├── report/        # Final written report and approved contribution record
├── source/        # Copy of the application source from this repository
├── database/      # database/schema.sql and safe sample-data instructions
├── diagrams/      # Mermaid files from this repository
├── tests/         # unittest files and test documentation
├── deployment/    # partner setup/deployment instructions
├── reviews/       # completed/confirmed review records
└── README.txt     # root submission summary
```

Do not include `instance/axiom.sqlite3`, real credentials, private student data, virtual environments, caches, or generated deployment secrets. The database package should contain the schema and instructions, not a generated production database. The repository’s `README.txt` can be used as the archive-level summary after the group confirms its contents.

