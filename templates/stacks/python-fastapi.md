# Python FastAPI Stack Snippet

Use this snippet in your custom `AGENTS.md` to define standard commands and rules for Python FastAPI backend applications.

## Technical Stack
- **Runtime/Language**: Python 3.10+
- **Framework**: FastAPI
- **Dependency Management**: Poetry
- **Data Validation**: Pydantic v2
- **Linter & Formatter**: Ruff
- **Database ORM**: SQLAlchemy or SQLModel
- **Testing**: Pytest

## Standard Commands
- **Install Dependencies**: `poetry install`
- **Run Locally**: `poetry run uvicorn app.main:app --reload`
- **Lint Code**: `poetry run ruff check .`
- **Auto-format Code**: `poetry run ruff format .`
- **Run Tests**: `poetry run pytest`
- **Run Tests with Coverage**: `poetry run pytest --cov=app --cov-report=html`

## Architectural Directory Structure
```
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   └── endpoints/    # Router endpoints
│   │   └── deps.py          # Shared dependencies (auth, db sessions)
│   ├── core/
│   │   ├── config.py        # Settings via Pydantic BaseSettings
│   │   ├── database.py      # DB engine and session configuration
│   │   └── security.py      # Password hashing, JWT utils
│   ├── models/              # Database models (SQLAlchemy/SQLModel)
│   ├── schemas/             # Pydantic data schemas
│   ├── crud/                # Create, Read, Update, Delete helpers
│   └── main.py              # FastAPI app initialization and middleware
├── tests/
│   ├── conftest.py          # Pytest fixtures (DB test session, client)
│   └── api/                 # Endpoint test suites
├── pyproject.toml
└── README.md
```

## Standard Development & Coding Rules
1. **Type Annotations**: All function signatures must include type annotations for arguments and return types.
2. **Asynchronous Handlers**: Path operations (`@router.get`, etc.) should use `async def` unless they run synchronous, blocking I/O calls without a threadpool.
3. **Dependency Injection**: Use FastAPI's `Depends()` for database sessions, authentication, and core configurations.
4. **Error Handling**: Use custom HTTPException subclasses or custom exception handlers in `app/main.py`. Return structured error JSON.
5. **Pydantic Validation**: Use strict validation options where appropriate and name variables using `snake_case` (use `alias` or `populate_by_name` for CamelCase interfaces).
