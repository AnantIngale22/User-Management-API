<!-- # Copilot Instructions for User Management API

## Project Overview
- **Framework:** FastAPI (REST API)
- **Database:** PostgreSQL (asyncpg for async, psycopg2 for sync)
- **ORM:** SQLAlchemy (models in `models.py`)
- **Authentication:** JWT-based, with password hashing (bcrypt via passlib)
- **User Roles:** `admin` and `user` (see `models.py`, `schemas.py`)
- **File Uploads:** User profile images stored in `uploads/` (mounted as `/static`)

## Key Files & Structure
- `main.py`: FastAPI app entrypoint, mounts static files, includes routers
- `auth.py`: Auth endpoints (register, login), JWT logic, password hashing
- `customers.py`: User profile endpoints (CRUD, profile image upload)
- `db.py`: Database connection/session setup, engine, metadata
- `models.py`: SQLAlchemy models (User, roles)
- `schemas.py`: Pydantic schemas for request/response validation
- `uploads/`: Stores user-uploaded files, organized by user
- `alembic/`: Database migrations (use Alembic for schema changes)

## Patterns & Conventions
- **Routers:** Each major domain (auth, users) has its own APIRouter, included in `main.py`.
- **DB Session:** Use `Depends(get_db)` for DB access in endpoints. See `db.py` and `auth.py` for the pattern.
- **Password Hashing:** Always hash passwords with `passlib.context.CryptContext` before storing.
- **JWT Auth:** Use `OAuth2PasswordBearer` and JWT tokens for protected endpoints. See `auth.py` for token creation/validation.
- **Role Checks:** Use the `role` field on `User` for access control. (See `models.py`, `schemas.py`)
- **Profile Images:** Uploaded via `/users/me` endpoints, saved under `uploads/user_{id}/`.

## Developer Workflows
- **Run the API:**
  ```sh
  uvicorn main:app --reload
  ```
- **Migrations:**
  - Edit models in `models.py`
  - Run Alembic commands (see `alembic/`)
- **Testing:** No explicit test suite found; add tests in new files as needed.
- **DB Access:** Use SQLAlchemy ORM via `Session` from `db.py`.

## Integration Points
- **External:**
  - PostgreSQL (see `db.py` for connection strings)
  - JWT (via `python-jose`)
  - Password hashing (via `passlib`)
- **Static Files:** Served at `/static` from `uploads/`

## Examples
- **Add a new endpoint:**
  - Create a new APIRouter in a file, import and include in `main.py`.
- **Add a new user field:**
  - Update `models.py` (SQLAlchemy), `schemas.py` (Pydantic), and run Alembic migration.

## Notes
- Follow FastAPI dependency injection patterns for DB and auth.
- Use Pydantic models for all request/response validation.
- Keep user-uploaded files organized by user in `uploads/`.

---
If any conventions or workflows are unclear, please ask for clarification or examples from the codebase. -->