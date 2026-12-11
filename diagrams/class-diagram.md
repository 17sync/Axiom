# Axiom module-oriented UML class diagram

The project is function-oriented. The `<<module>>` artifacts below are real Python modules; only `Config` is a project-defined Python class. This avoids inventing domain classes that do not exist in the implementation.

```mermaid
classDiagram
    class Config {
        +SECRET_KEY
        +DATABASE
        +SESSION_COOKIE_HTTPONLY
        +SESSION_COOKIE_SAMESITE
    }
    class AppModule {
        <<module>>
        +create_app(config_class)
    }
    class DatabaseModule {
        <<module>>
        +get_db()
        +init_db()
        +close_db()
    }
    class CommonRoutes {
        <<module>>
        +login_required(view)
        +roles_required(roles)
        +csrf_token()
        +validate_csrf(token)
    }
    class UserModel {
        <<module>>
        +get_by_id(id)
        +create(...)
        +authenticate(email, password)
    }
    class QuizModel {
        <<module>>
        +get(id)
        +is_available(quiz)
        +link_question(...)
    }
    class AttemptModel {
        <<module>>
        +create(...)
        +save_answer(...)
        +submit(id)
        +result_breakdown(id)
    }
    class ValidationModule {
        <<module>>
        +clean_text(value)
        +valid_email(value)
        +positive_int(value)
        +optional_datetime(value)
    }
    class AuthBlueprint {
        <<module>>
        +register()
        +login()
        +logout()
    }
    class TeacherBlueprint {
        <<module>>
        +dashboard()
        +create_quiz()
        +create_question()
        +attempt_detail(id)
    }
    class StudentBlueprint {
        <<module>>
        +dashboard()
        +result(id)
    }
    class QuizBlueprint {
        <<module>>
        +start(quiz_id)
        +take(attempt_id)
        +save_answer(attempt_id)
        +submit(attempt_id)
    }

    AppModule --> Config
    AppModule --> DatabaseModule
    AppModule --> CommonRoutes
    AppModule --> AuthBlueprint
    AppModule --> TeacherBlueprint
    AppModule --> StudentBlueprint
    AppModule --> QuizBlueprint
    AuthBlueprint --> UserModel
    TeacherBlueprint --> QuizModel
    TeacherBlueprint --> AttemptModel
    StudentBlueprint --> QuizModel
    StudentBlueprint --> AttemptModel
    QuizBlueprint --> QuizModel
    QuizBlueprint --> AttemptModel
    UserModel --> DatabaseModule
    QuizModel --> DatabaseModule
    AttemptModel --> DatabaseModule
    AuthBlueprint --> ValidationModule
    TeacherBlueprint --> ValidationModule
```

