# University Management Platform - Backend

A comprehensive backend API for managing university operations including students, teachers, courses, schedules, absences, and administrative functions.

## Features

- **User Authentication & Authorization** with JWT tokens
- **Role-Based Access Control** (Admin, Teacher, Student, Staff)
- **Department Management** - Organize university by departments
- **Specialty & Level Management** - Handle different academic programs
- **Teacher & Student Management** - Complete CRUD operations
- **Course Scheduling** with conflict detection
- **Absence Tracking** with justification workflow
- **Internal Messaging** system
- **Event Management** for university calendar
- **CSV Import/Export** for bulk operations
- **RESTful API** with automatic documentation

## Technology Stack

- **FastAPI** - Modern Python web framework
- **PostgreSQL 17** - Relational database
- **SQLAlchemy** - ORM for database operations
- **Alembic** - Database migrations
- **JWT** - Secure authentication
- **Docker & Docker Compose** - Containerization
- **Pydantic** - Data validation
- **BCrypt** - Password hashing

## Project Structure

```
backend/
├── app/
│   ├── models/          # SQLAlchemy ORM models
│   ├── schemas/         # Pydantic request/response schemas
│   ├── routers/         # API route handlers
│   ├── services/        # Business logic layer
│   ├── utils/           # Utility functions (security, helpers)
│   ├── main.py          # FastAPI application entry point
│   ├── config.py        # Configuration management
│   ├── database.py      # Database connection
│   └── dependencies.py  # Shared dependencies
├── alembic/             # Database migrations
├── tests/               # Unit and integration tests
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- PostgreSQL 17 (if running locally without Docker)

### Setup with Docker (Recommended)

1. **Clone the repository**
   ```bash
   cd university-managment-platform
   ```

2. **Start services**
   ```bash
   docker-compose up -d
   ```

3. **Access the API**
   - API: http://localhost:8000
   - Interactive API docs: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

### Setup without Docker

1. **Create virtual environment**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

4. **Run migrations**
   ```bash
   alembic upgrade head
   ```

5. **Start the server**
   ```bash
   uvicorn app.main:app --reload
   ```

## Database Setup

### Running Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1
```

### Create Initial Admin User

After running migrations, create an admin user:

```python
# Run Python script or use SQL
INSERT INTO utilisateur (id, nom, prenom, email, role, login, mdp_hash)
VALUES (
    gen_random_uuid(),
    'Admin',
    'System',
    'admin@university.edu',
    'admin',
    'admin',
    -- Password: Admin123! (hashed with bcrypt)
    '$2b$12$...'  -- Use a proper bcrypt hash
);
```

## API Documentation

### Authentication

All endpoints (except `/api/auth/login`) require a JWT token in the Authorization header:

```
Authorization: Bearer <your_jwt_token>
```

### Main Endpoints

- **Authentication**: `/api/auth/*`
- **Users**: `/api/users/*`
- **Departments**: `/api/departments/*`
- **Specialties**: `/api/specialties/*`
- **Levels**: `/api/levels/*`
- **Groups**: `/api/groups/*`
- **Teachers**: `/api/teachers/*`
- **Students**: `/api/students/*`
- **Subjects**: `/api/subjects/*`
- **Rooms**: `/api/rooms/*`
- **Schedules**: `/api/schedules/*`
- **Absences**: `/api/absences/*`
- **Events**: `/api/events/*`
- **Messages**: `/api/messages/*`
- **CSV Operations**: `/api/csv/*`

For complete API documentation, visit `/docs` when the server is running.

## CSV Import Format

### Students CSV
```csv
cin,nom,prenom,email,id_groupe,id_specialite
ABC123,Doe,John,john.doe@example.com,<group-uuid>,<specialty-uuid>
```

### Teachers CSV
```csv
cin,nom,prenom,email,id_departement
XYZ789,Smith,Jane,jane.smith@example.com,<department-uuid>
```

## Development

### Running Tests

```bash
pytest
```

### Code Style

```bash
# Format code
black app/

# Lint code
flake8 app/
```

### Adding a New Model

1. Create model in `app/models/`
2. Create schemas in `app/schemas/`
3. Create router in `app/routers/`
4. Add router to `app/main.py`
5. Create migration: `alembic revision --autogenerate -m "add model"`
6. Run migration: `alembic upgrade head`

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| DATABASE_URL | PostgreSQL connection string | postgresql://postgres:postgres@db:5432/university_db |
| SECRET_KEY | JWT secret key | (required in production) |
| ALGORITHM | JWT algorithm | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Token expiration | 1440 (24 hours) |
| DEBUG | Debug mode | True |
| CORS_ORIGINS | Allowed origins | http://localhost:3000,http://localhost:5173 |

## Security

- Passwords are hashed using BCrypt with 12 salt rounds
- JWT tokens expire after 24 hours (configurable)
- CORS is configured for specific origins
- SQL injection protection via SQLAlchemy ORM
- Input validation via Pydantic schemas

## Troubleshooting

### Database Connection Issues

```bash
# Check if PostgreSQL is running
docker-compose ps

# View logs
docker-compose logs backend
docker-compose logs db
```

### Migration Issues

```bash
# Reset database (WARNING: destroys data)
docker-compose down -v
docker-compose up -d
```

### Port Already in Use

```bash
# Change port in docker-compose.yml
ports:
  - "8001:8000"  # Use port 8001 instead
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Write tests
4. Submit a pull request

## License

This project is part of a university assignment.

## Support

For issues and questions, please open an issue in the repository.
