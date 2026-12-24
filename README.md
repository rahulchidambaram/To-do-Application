# 🚀 FastAPI To-Do Application

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

## 📖 Overview

A full-stack To-Do Management Application built using Python 
and FastAPI, featuring RESTful APIs, JWT-based authentication,
role-based access control, PostgreSQL database integration,
and a server-rendered user interface using Jinja2 templates.

This project demonstrates practical backend development 
concepts, including database management, authentication,
authorization, dependency injection, API validation,
database migrations, and automated testing.

---

## ✨ Features

### Authentication and Authorization

- User registration and login
- JWT-based authentication
- OAuth2 password bearer authentication
- Password hashing using bcrypt
- Token expiration and validation
- Role-based access control
- Protected API endpoints

### To-Do Management

- Create new tasks
- View personal tasks
- Update existing tasks
- Delete tasks
- Mark tasks as completed
- Assign priority levels from 1 to 5
- User-specific task ownership

### User Management

- View user profile
- Change password
- Update phone number

### Administrator Management

- View tasks across all users
- Delete tasks across users
- Role-based endpoint authorization

### Additional Features

- Interactive Swagger API documentation
- PostgreSQL database integration
- SQLAlchemy ORM
- Alembic database migrations
- Pydantic request validation
- Jinja2 frontend templates
- Automated API tests using pytest
- Application health check endpoint

---

## 🛠️ Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| FastAPI | Backend framework |
| PostgreSQL | Relational database |
| SQLAlchemy | Object Relational Mapping |
| Pydantic | Data validation |
| Alembic | Database migrations |
| JWT | Token-based authentication |
| OAuth2 | Authentication mechanism |
| Passlib & bcrypt | Password hashing |
| Jinja2 | HTML template rendering |
| HTML, CSS, JavaScript | Frontend |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| Swagger UI | Interactive API documentation |

---

## 🏗️ Application Architecture

```mermaid
flowchart TD
    A[Client / Browser] --> B[FastAPI Application]
    B --> C[Authentication and Authorization]
    C --> D[API Routers]
    D --> E[Auth Router]
    D --> F[To-Do Router]
    D --> G[Admin Router]
    D --> H[User Router]
    E --> I[SQLAlchemy ORM]
    F --> I
    G --> I
    H --> I
    I --> J[(PostgreSQL Database)]
    B --> K[Jinja2 Templates]
    K --> A
```

---

## 📂 Project Structure

```text
To-do-Application/
│
├── TodoApp/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── alembic.ini
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── todos.py
│   │   ├── admin.py
│   │   └── users.py
│   │
│   ├── templates/
│   │   ├── layout.html
│   │   ├── navbar.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── todo.html
│   │   ├── add-todo.html
│   │   └── edit-todo.html
│   │
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   ├── alembic/
│   │   ├── versions/
│   │   └── env.py
│   │
│   └── test/
│       ├── __init__.py
│       ├── test_main.py
│       ├── test_auth.py
│       ├── test_todos.py
│       ├── test_admin.py
│       ├── test_users.py
│       └── utils.py
│
├── Book_Project/
│   ├── books.py
│   └── books2.py
│
├── PythonRefresher/
├── requirements.txt
├── req.txt
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Ensure the following are installed:

- Python (compatible with requirements.txt)
- PostgreSQL
- Git
- pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/rahulchidambaram/To-do-Application.git

cd To-do-Application
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE "TodoApplicationDatabase";
```

Update the database connection string in:

```text
TodoApp/database.py
```

Example connection string:

```python
SQLALCHEMY_DATABASE_URL = (
    "postgresql://username:password@localhost:5432/TodoApplicationDatabase"
)
```

Replace the username and password with your local
PostgreSQL credentials.

Also update the database URL in:

```text
TodoApp/alembic.ini
```

The application automatically creates missing tables
using SQLAlchemy when it starts.

For production environments, database credentials should
be managed using environment variables.

### Step 5: Start the Application

Run the following command from the repository root:

```bash
uvicorn TodoApp.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

---

## 🌐 Application URLs

| Page | URL |
|------|-----|
| Application | http://localhost:8000 |
| Login | http://localhost:8000/auth/login-page |
| Registration | http://localhost:8000/auth/register-page |
| To-Do Dashboard | http://localhost:8000/todos/todo-page |
| Add To-Do | http://localhost:8000/todos/add-todo-page |
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |
| Health Check | http://localhost:8000/healthy |

---

## 📡 API Endpoints

### Authentication APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/` | Register a new user |
| POST | `/auth/token` | Login and generate JWT token |

### To-Do APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/todos/` | Get all tasks of the current user |
| GET | `/todos/todo/{todo_id}` | Get a specific task |
| POST | `/todos/todo` | Create a new task |
| PUT | `/todos/todo/{todo_id}` | Update an existing task |
| DELETE | `/todos/todo/{todo_id}` | Delete a task |

### User APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/users/` | Get current user details |
| PUT | `/users/change_password` | Change password |
| PUT | `/users/phone_number/{phone_number}` | Update phone number |

### Admin APIs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/admin/todo` | Get all users' tasks |
| DELETE | `/admin/todo/{todo_id}` | Delete any task |

### Health Check API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/healthy` | Check application health |

---

## 🔐 Authentication Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant A as FastAPI
    participant D as Database

    U->>A: Register Account
    A->>A: Hash Password
    A->>D: Store User Details
    U->>A: Login with Credentials
    A->>D: Retrieve User
    D-->>A: User Details
    A->>A: Verify Password
    A->>A: Generate JWT Token
    A-->>U: Return Access Token
    U->>A: Request with Bearer Token
    A->>A: Validate JWT
    A->>D: Perform Database Operation
    D-->>A: Return Result
    A-->>U: API Response
```

Protected API requests require an authorization header:

```http
Authorization: Bearer <access_token>
```

The JWT access token is configured to expire after
20 minutes.

---

## 📝 Sample API Requests

### Register a User

**POST** `/auth/`

```json
{
  "username": "rahul",
  "email": "rahul@example.com",
  "first_name": "Rahul",
  "last_name": "Chidambaram",
  "password": "ExamplePassword123",
  "role": "user",
  "phone_number": "9876543210"
}
```

### Login

**POST** `/auth/token`

Content Type:

```text
application/x-www-form-urlencoded
```

Form Data:

```text
username=rahul
password=ExamplePassword123
```

Example response:

```json
{
  "access_token": "<generated_jwt_token>",
  "token_type": "bearer"
}
```

### Create a To-Do

**POST** `/todos/todo`

```json
{
  "title": "Learn FastAPI",
  "description": "Complete authentication and database integration",
  "priority": 5,
  "complete": false
}
```

### Update a To-Do

**PUT** `/todos/todo/1`

```json
{
  "title": "Learn FastAPI",
  "description": "Completed FastAPI learning",
  "priority": 5,
  "complete": true
}
```

### Change Password

**PUT** `/users/change_password`

```json
{
  "password": "ExamplePassword123",
  "new_password": "NewExamplePassword456"
}
```

---

## 🗄️ Database Design

The application uses two primary database tables:
`users` and `todos`.

```mermaid
erDiagram
    USERS ||--o{ TODOS : owns

    USERS {
        int id PK
        string email UK
        string username UK
        string first_name
        string last_name
        string hashed_password
        boolean is_active
        string role
        string phone_number
    }

    TODOS {
        int id PK
        string title
        string description
        int priority
        boolean complete
        int owner_id FK
    }
```

### Database Relationships

- One user can own multiple to-do items.
- Each to-do item belongs to a user.
- The `owner_id` column references the user's primary key.
- SQLAlchemy ORM manages database operations.

---

## 🔄 Database Migrations

Alembic is included for managing database schema changes.

Navigate to the TodoApp directory:

```bash
cd TodoApp
```

Check the current migration revision:

```bash
alembic current
```

Generate a migration after modifying the models:

```bash
alembic revision --autogenerate -m "Update database schema"
```

Apply pending migrations:

```bash
alembic upgrade head
```

View migration history:

```bash
alembic history
```

**Note:** The existing migration adds the phone_number
column to the users table. A fresh database created by
SQLAlchemy already contains this column. Review and
reconcile the existing schema and migration history before
applying migrations to avoid duplicate-column errors.

---

## 🧪 Automated Testing

The application includes automated tests using pytest
and FastAPI TestClient.

### Test Modules

| Test File | Purpose |
|-----------|---------|
| test_main.py | Application health check |
| test_auth.py | Authentication testing |
| test_todos.py | To-do CRUD testing |
| test_admin.py | Administrator endpoint testing |
| test_users.py | User management testing |
| utils.py | Test utilities and fixtures |

### Run All Tests

From the repository root:

```bash
python -m pytest TodoApp/test -v
```

### Run a Specific Test File

```bash
python -m pytest TodoApp/test/test_auth.py -v
```

### Run Tests with Console Output

```bash
python -m pytest TodoApp/test -v -s
```

### Generate a Coverage Report

Install the coverage plugin:

```bash
pip install pytest-cov
```

Run tests with coverage:

```bash
python -m pytest TodoApp/test --cov=TodoApp --cov-report=html
```

Open the generated report:

```text
htmlcov/index.html
```

Ensure the application and test database configurations
are correct before running the test suite.

---

## 📚 Additional Learning Projects

### Book Project

A standalone FastAPI project demonstrating:

- REST API fundamentals
- GET, POST, PUT and DELETE methods
- Path parameters
- Query parameters
- Pydantic models
- Request validation
- HTTP status codes
- Exception handling

Run the basic Book API:

```bash
uvicorn Book_Project.books:app --reload
```

Run the advanced Book API:

```bash
uvicorn Book_Project.books2:app --reload
```

These projects use in-memory collections for data storage.

### Python Refresher

Contains Python practice exercises covering:

- Python fundamentals
- Functions
- Lists and dictionaries
- Object-oriented programming
- Classes and objects
- Inheritance
- Encapsulation
- Polymorphism
- Composition

---

## 🎯 Key Learning Outcomes

This project demonstrates practical experience with:

- RESTful API development
- Backend application architecture
- Authentication and authorization
- JWT token management
- Database design and relationships
- SQLAlchemy ORM
- Dependency injection
- Pydantic data validation
- Database migrations
- Automated API testing
- Server-side HTML rendering
- Modular application development

---

## 🔒 Security and Production Readiness

This application is currently intended for learning
and local development.

Before deploying to production:

- Replace and rotate the hard-coded JWT signing key.
- Move database credentials to environment variables.
- Restrict administrator role assignment during registration.
- Exclude password hashes from user API responses.
- Enforce ownership checks on all task-related routes.
- Implement secure cookie handling.
- Remove local database files from version control.
- Configure HTTPS.
- Review database migration history.

---

## 🚧 Future Enhancements

- [ ] Environment variable configuration
- [ ] Refresh token implementation
- [ ] Email verification
- [ ] Forgot password functionality
- [ ] Task categories and labels
- [ ] Task deadlines and reminders
- [ ] Search, filtering and pagination
- [ ] React frontend integration
- [ ] Docker containerization
- [ ] GitHub Actions CI/CD pipeline
- [ ] Cloud deployment
- [ ] Structured logging and monitoring
- [ ] Redis caching
- [ ] AI-powered task prioritization

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a pull request.

```bash
git checkout -b feature/new-feature

git add .

git commit -m "Add new feature"

git push origin feature/new-feature
```

---

## 👨‍💻 Author

### Rahul Chidambaram

Full Stack Developer | React | Python | FastAPI | AI Enthusiast

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github)](https://github.com/rahulchidambaram)

---

## ⭐ Support

If you find this project useful, consider giving the
repository a star.

Built with Python, FastAPI, and a passion for learning.
