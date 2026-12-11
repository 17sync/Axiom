# Examination submission — activity diagram

```mermaid
flowchart TD
    A([Student opens attempt]) --> B{Owner and active attempt?}
    B -- No --> X[Return authorization/not-found response]
    B -- Yes --> C{Deadline passed?}
    C -- Yes --> D[Grade with unanswered answers]
    C -- No --> E[Display questions without correct answers]
    E --> F[Student selects option]
    F --> G{Answer valid and question belongs to quiz?}
    G -- No --> H[Return validation error]
    G -- Yes --> I[Save or update attempt answer]
    I --> J{Student submits?}
    J -- No --> F
    J -- Yes --> K{Attempt still in progress?}
    K -- No --> L[Reject repeat submission]
    K -- Yes --> D
    D --> M[Compare selected options to stored correct options]
    M --> N[Calculate weighted score and percentage]
    N --> O[Store submitted or expired status]
    O --> P[Show result summary]
```

