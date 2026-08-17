# FastAPI Backend - Content Management System

A modern, secure, and scalable FastAPI backend application designed for managing users and content posts with JWT authentication, role-based access control, and comprehensive CRUD operations.

## Overview

This project provides a robust REST API built with **FastAPI** for a content management system. It features user authentication, post management, and role-based authorization. The application is production-ready with proper error handling, data validation, and security best practices.

### Key Features

-  **User Authentication** - JWT-based token authentication with Bearer scheme
-  **User Management** - Register, retrieve, and delete users with role-based access
-  **Post Management** - Create, read, update, and delete posts with rich metadata
-  **Advanced Search** - Full-text search across posts (title, content, author, category)
-  **Security** - Password hashing with bcrypt/Argon2, JWT token validation, custom OAuth2 scheme
-  **Database** - SQLite with SQLModel ORM for type-safe database operations
-  **Modern Tech Stack** - Built with FastAPI, Pydantic, SQLModel, and Python 3.10+
-  **API Documentation** - Auto-generated OpenAPI/Swagger documentation
-  **Environment Configuration** - 12-factor app compatible with .env support

---

## Project Structure

```
fastApiBack/
├── main.py                 # FastAPI application entry point
├── database.py             # Database configuration and session management
├── auth_scheme.py          # Custom OAuth2 Bearer token scheme
├── requirements.txt        # Project dependencies
├── .env.example            # Environment variables template
│
├── models/                 # Pydantic & SQLModel models
│   ├── users.py            # User model and schemas (Create, Update)
│   ├── posts.py            # Post model and schemas (Create, Update)
│   ├── schemas.py          # Token and authentication schemas
│   └── __init__.py
│
├── routers/                # API route handlers (controllers)
│   ├── auth.py             # Authentication endpoints (login, token, profile)
│   ├── users.py            # User management endpoints
│   ├── posts.py            # Post management endpoints
│   ├── files.py            # File upload endpoints (optional)
│   └── __init__.py
│
└── crud/                   # Business logic & database operations
    ├── crudAuth.py         # Authentication utilities & token management
    ├── crudUS.py           # User CRUD operations
    ├── crudDB.py           # Post CRUD operations
    └── __init__.py
```

---

## Quick Start

### Prerequisites

- Python 3.10+
- pip or poetry
- SQLite3 (included with Python)

### Installation

1. **Clone or download the project**
```bash
cd /path/to/fastApiBack
```

2. **Create and activate virtual environment** (recommended)
```bash
# On Linux/macOS
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your configuration (optional for development)
```

5. **Run the application**
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### Access API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi[standard]` | Modern Python web framework for building APIs |
| `pydantic` | Data validation using Python type hints |
| `sqlmodel` | SQL database ORM combining SQLAlchemy and Pydantic |
| `passlib[bcrypt]` | Password hashing and verification |
| `python-jose[cryptography]` | JOSE implementation for JWT tokens |
| `pyjwt` | JWT encoding and decoding |
| `pwdlib` | Advanced password hashing (Argon2, bcrypt) |
| `pwdlib[argon2]` | Argon2 password hashing algorithm |
| `python-dotenv` | Environment variable management from .env files |

---

## Environment Variables

Create a `.env` file based on `.env.example`:

```env
# JWT Configuration
SECRET_KEY=your_secret_key_here_min_32_chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
TOKEN_URL=token

# Password Hashing
HASH_KEY=your_hash_key_for_dummy_verification

# Database
DATABASE_FILENAME=database.db
DATABASE_URL=sqlite:///database.db
```

**Security Note**: Change the `SECRET_KEY` in production to a strong, random value.

---

## API Endpoints

### Authentication (`/auth`)

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/auth/token` | Login and get access token | ❌ |
| GET | `/auth/me/` | Get current user profile | ✅ |
| GET | `/auth/me/items/` | Get user's items | ✅ |

### Users (`/users`)

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/users/` | List all users | ❌ |
| GET | `/users/{username}` | Get user by username | ❌ |
| POST | `/users/register` | Register new user | ❌ |
| DELETE | `/users/{username}` | Delete user | ❌ |

### Posts (`/posts`)

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/posts/` | List all posts or search | ❌ |
| GET | `/posts/{post_id}` | Get post by ID | ❌ |
| POST | `/posts/` | Create new post | ❌ |
| PATCH | `/posts/{post_id}` | Update post | ❌ |
| DELETE | `/posts/{post_id}` | Delete post | ❌ |

---

## Usage Examples

### 1. Register a New User

```bash
curl -X POST "http://localhost:8000/users/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "secure_password_123"
  }'
```

**Response:**
```json
{
  "message": "Created",
  "username": "john_doe"
}
```

### 2. Login and Get Token

```bash
curl -X POST "http://localhost:8000/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john_doe&password=secure_password_123"
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Get Current User Profile

```bash
curl -X GET "http://localhost:8000/auth/me/" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

**Response:**
```json
{
  "user_id": "550e8400-e29b-41d4-a716-446655440000",
  "username": "john_doe",
  "user_role": "AMELE",
  "created_at": "2024-01-15T10:30:00Z",
  "disabled": false
}
```

### 4. Create a New Post

```bash
curl -X POST "http://localhost:8000/posts/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Post",
    "content": "This is the content of my first post.",
    "author": "john_doe",
    "category": "technology",
    "image_name": "hero.jpg",
    "image_url": "https://example.com/images/hero.jpg"
  }'
```

**Response:**
```json
{
  "message": "Created",
  "post_id": "660e8400-e29b-41d4-a716-446655440001"
}
```

### 5. Search Posts

```bash
curl -X GET "http://localhost:8000/posts/?q=technology&q=python" \
  -H "Content-Type: application/json"
```

Searches across post title, content, author, and category fields.

### 6. Update a Post

```bash
curl -X PATCH "http://localhost:8000/posts/660e8400-e29b-41d4-a716-446655440001" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Post Title",
    "content": "Updated content"
  }'
```

### 7. Delete a Post

```bash
curl -X DELETE "http://localhost:8000/posts/660e8400-e29b-41d4-a716-446655440001"
```

---

## Database Schema

### Users Table
```sql
CREATE TABLE user (
    user_id UUID PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    user_role VARCHAR(50) NOT NULL,
    created_at TIMESTAMP NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    disabled BOOLEAN DEFAULT FALSE
);
```

### Posts Table
```sql
CREATE TABLE post (
    post_id UUID PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    author VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    image_name VARCHAR(255),
    image_url VARCHAR(500),
    date TIMESTAMP NOT NULL
);
```

---

## Security Features

- **Password Hashing**: Uses `pwdlib` with bcrypt and Argon2 for secure password storage
- **JWT Tokens**: Time-limited access tokens with configurable expiration
- **Custom OAuth2 Scheme**: Bearer token validation with proper error handling
- **Timing Attack Protection**: Dummy hash verification prevents username enumeration
- **Input Validation**: Pydantic models ensure data type and format validation
- **Error Handling**: Consistent error responses with appropriate HTTP status codes

### Password Security Best Practices

- Passwords are hashed using bcrypt/Argon2 before storage
- Passwords are never logged or exposed in responses
- Password verification includes timing attack protection
- Token expiration enforces periodic re-authentication

---

## Testing the API

### Using Swagger UI (Interactive)
1. Navigate to http://localhost:8000/docs
2. Click on any endpoint to expand it
3. Click "Try it out" to test the endpoint
4. Enter parameters and click "Execute"

### Using cURL (Command Line)
See usage examples above.

### Using Python Requests
```python
import requests

# Login
response = requests.post(
    "http://localhost:8000/auth/token",
    data={"username": "john_doe", "password": "password"}
)
token = response.json()["access_token"]

# Get current user
headers = {"Authorization": f"Bearer {token}"}
response = requests.get("http://localhost:8000/auth/me/", headers=headers)
print(response.json())
```

---

## Adding New Endpoints

1. Create model in `models/` directory (if needed)
2. Create router in `routers/` directory
3. Create CRUD operations in `crud/` directory
4. Include router in `main.py`:
```python
from routers.new_feature import router as new_router
app.include_router(new_router)
```

---

## Troubleshooting

### Database Issues
- **Issue**: `database.db not found`
  - **Solution**: Database is auto-created on first run. Check write permissions.

### Token Errors
- **Issue**: `Invalid token` or `Token expired`
  - **Solution**: Ensure `SECRET_KEY` matches between token creation and validation. Re-login to get a new token.

### Authentication Failures
- **Issue**: `Could not validate credentials`
  - **Solution**: Check that Bearer token is included in Authorization header: `Authorization: Bearer <token>`

---