# Axiom use case diagram

```mermaid
flowchart LR
    Visitor((Visitor))
    Student((Student))
    Teacher((Teacher))
    Admin((Administrator))

    Register[Register student account]
    Login[Log in / log out]
    Browse[View available and upcoming quizzes]
    Take[Start and take timed examination]
    Results[View personal results and history]
    Build[Create/edit quizzes and MCQs]
    Publish[Publish or unpublish owned quiz]
    Review[Review owned student attempts]
    Users[Manage users and roles]
    Stats[View platform statistics and all quizzes]

    Visitor --> Register
    Visitor --> Login
    Student --> Login
    Student --> Browse
    Student --> Take
    Student --> Results
    Teacher --> Login
    Teacher --> Build
    Teacher --> Publish
    Teacher --> Review
    Admin --> Login
    Admin --> Users
    Admin --> Stats
```

