# User Management API

A comprehensive FastAPI-based user management system with authentication, authorization, and file upload capabilities.

## Features

- 🔐 JWT-based authentication
- 👥 User registration and login
- 🛡️ Role-based access control (Admin/User)
- 📁 Secure file upload for profile pictures
- 📊 User management with pagination and search
- 🐳 Docker support
- ✅ Comprehensive test suite

## Tech Stack

- **Backend**: FastAPI, Python 3.11+
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens with Argon2 password hashing
- **Testing**: Pytest with async support
- **Containerization**: Docker & Docker Compose

## Quick Start

### Using Docker (Recommended)

1. Clone the repository
2. Run with Docker Compose:
```bash
docker-compose up --build
```

### Local Development

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up PostgreSQL database and update connection strings in `config.py`

4. Run the application:
```bash
uvicorn main:app --reload
```

## API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Testing

Run the test suite:
```bash
pytest -v
```

## Environment Variables

Create a `.env` file with:
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=postgresql+asyncpg://user:password@localhost/dbname
SYNC_DATABASE_URL=postgresql+psycopg2://user:password@localhost/dbname
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## API Endpoints

### Authentication
- `POST /auth/` - Register new user
- `POST /auth/token` - Login and get JWT token

### User Management
- `GET /users/me` - Get current user profile
- `PUT /users/me` - Update current user profile
- `POST /users/me/upload` - Upload profile picture
- `GET /users/userlist` - List all users (Admin only)
- `PUT /users/{id}/role` - Change user role (Admin only)
- `DELETE /users/{id}` - Delete user (Admin only)

## Project Structure

```
├── main.py              # FastAPI application entry point
├── auth.py              # Authentication routes and logic
├── customers.py         # User management routes
├── models.py            # SQLAlchemy database models
├── schemas.py           # Pydantic request/response schemas
├── db.py                # Database configuration
├── config.py            # Application configuration
├── docker-compose.yml   # Docker services configuration
├── Dockerfile           # Docker image configuration
├── requirements.txt     # Python dependencies
└── tests/               # Test files
```

## License

This project is licensed under the MIT License.