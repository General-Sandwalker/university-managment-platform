# University Management Platform - Backend Development Prompt

## Project Overview
Build a comprehensive backend API for a university management platform that handles student records, staff management, course scheduling, attendance tracking, messaging, and administrative functions. This system serves as the central hub for university operations, allowing administrators to manage all aspects of academic life.

## Technology Stack
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL 17
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens)
- **Password Hashing**: bcrypt
- **Environment**: Python 3.11+ with venv
- **Containerization**: Docker & Docker Compose
- **Migration Tool**: Alembic
- **Validation**: Pydantic
- **CORS**: Enabled for frontend integration

## Project Structure
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Configuration and environment variables
│   ├── database.py             # Database connection and session management
│   ├── dependencies.py         # Shared dependencies (auth, db session)
│   ├── models/                 # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── department.py
│   │   ├── specialty.py
│   │   ├── level.py
│   │   ├── subject.py
│   │   ├── teacher.py
│   │   ├── student.py
│   │   ├── group.py
│   │   ├── room.py
│   │   ├── schedule.py
│   │   ├── absence.py
│   │   ├── event.py
│   │   └── message.py
│   ├── schemas/                # Pydantic schemas for request/response
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── department.py
│   │   ├── specialty.py
│   │   ├── level.py
│   │   ├── subject.py
│   │   ├── teacher.py
│   │   ├── student.py
│   │   ├── group.py
│   │   ├── room.py
│   │   ├── schedule.py
│   │   ├── absence.py
│   │   ├── event.py
│   │   ├── message.py
│   │   └── auth.py
│   ├── routers/                # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── departments.py
│   │   ├── specialties.py
│   │   ├── levels.py
│   │   ├── subjects.py
│   │   ├── teachers.py
│   │   ├── students.py
│   │   ├── groups.py
│   │   ├── rooms.py
│   │   ├── schedules.py
│   │   ├── absences.py
│   │   ├── events.py
│   │   ├── messages.py
│   │   └── csv_import.py
│   ├── services/               # Business logic layer
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── csv_service.py
│   │   ├── schedule_service.py
│   │   ├── notification_service.py
│   │   └── analytics_service.py
│   └── utils/                  # Utility functions
│       ├── __init__.py
│       ├── security.py         # Password hashing, JWT creation
│       ├── validators.py       # Custom validation functions
│       └── helpers.py          # General helper functions
├── alembic/                    # Database migrations
│   ├── versions/
│   └── env.py
├── tests/                      # Unit and integration tests
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_students.py
│   └── test_schedules.py
├── .env.example               # Example environment variables
├── .gitignore
├── Dockerfile
├── requirements.txt
├── alembic.ini
└── README.md
```

## Database Schema

### Tables and Relationships

1. **Utilisateur (User)**
   - id (Primary Key, UUID)
   - nom (String, not null)
   - prenom (String, not null)
   - email (String, unique, not null)
   - role (Enum: admin, teacher, student, staff)
   - login (String, unique, not null)
   - mdp_hash (String, not null)
   - created_at (Timestamp)
   - updated_at (Timestamp)

2. **Département (Department)**
   - id (Primary Key, UUID)
   - nom (String, unique, not null)
   - created_at (Timestamp)

3. **Spécialité (Specialty)**
   - id (Primary Key, UUID)
   - nom (String, not null)
   - id_departement (Foreign Key → Département)
   - created_at (Timestamp)

4. **Niveau (Level)**
   - id (Primary Key, UUID)
   - nom (String, not null) # e.g., "L1", "L2", "L3", "M1", "M2"
   - id_specialite (Foreign Key → Spécialité)
   - created_at (Timestamp)

5. **Enseignant (Teacher)**
   - id (Primary Key, UUID)
   - nom (String, not null)
   - prenom (String, not null)
   - email (String, unique, not null)
   - cin (String, unique, not null)
   - id_departement (Foreign Key → Département)
   - created_at (Timestamp)

6. **Groupe (Group)**
   - id (Primary Key, UUID)
   - nom (String, not null) # e.g., "Group A", "Group B"
   - id_niveau (Foreign Key → Niveau)
   - created_at (Timestamp)

7. **Étudiant (Student)**
   - id (Primary Key, UUID)
   - nom (String, not null)
   - prenom (String, not null)
   - email (String, unique, not null)
   - cin (String, unique, not null)
   - id_groupe (Foreign Key → Groupe)
   - id_specialite (Foreign Key → Spécialité)
   - created_at (Timestamp)

8. **Matière (Subject)**
   - id (Primary Key, UUID)
   - nom (String, not null)
   - id_niveau (Foreign Key → Niveau)
   - id_enseignant (Foreign Key → Enseignant)
   - created_at (Timestamp)

9. **Salle (Room)**
   - id (Primary Key, UUID)
   - code (String, unique, not null) # e.g., "A101", "B205"
   - type (String, not null) # e.g., "lecture_hall", "lab", "office"
   - capacite (Integer, not null)
   - created_at (Timestamp)

10. **EmploiTemps (Schedule)**
    - id (Primary Key, UUID)
    - date (Date, not null)
    - heure_debut (Time, not null)
    - heure_fin (Time, not null)
    - id_salle (Foreign Key → Salle)
    - id_matiere (Foreign Key → Matière)
    - id_groupe (Foreign Key → Groupe)
    - id_enseignant (Foreign Key → Enseignant)
    - created_at (Timestamp)

11. **Absence (Absence)**
    - id (Primary Key, UUID)
    - id_etudiant (Foreign Key → Étudiant)
    - id_emploi (Foreign Key → EmploiTemps)
    - motif (String, nullable)
    - statut (Enum: justified, unjustified, pending)
    - created_at (Timestamp)
    - updated_at (Timestamp)

12. **Événement (Event)**
    - id (Primary Key, UUID)
    - titre (String, not null)
    - type (String, not null) # e.g., "exam", "holiday", "meeting"
    - date (Date, not null)
    - description (Text, nullable)
    - created_at (Timestamp)

13. **Message (Message)**
    - id (Primary Key, UUID)
    - id_expediteur (Foreign Key → Utilisateur)
    - id_destinataire (Foreign Key → Utilisateur)
    - contenu (Text, not null)
    - date (Timestamp, not null)
    - read (Boolean, default false)
    - created_at (Timestamp)

## API Endpoints

### Authentication & Authorization

#### POST /api/auth/login
- **Purpose**: Authenticate user and return JWT token
- **Request Body**: `{ "login": "string", "password": "string" }`
- **Response**: `{ "access_token": "string", "token_type": "bearer", "user": {...} }`
- **Status Codes**: 200 (success), 401 (invalid credentials)

#### GET /api/auth/me
- **Purpose**: Get current authenticated user's information
- **Authentication**: Required (JWT)
- **Response**: User object
- **Status Codes**: 200 (success), 401 (unauthorized)

#### POST /api/auth/change-password
- **Purpose**: Change user's password
- **Authentication**: Required (JWT)
- **Request Body**: `{ "old_password": "string", "new_password": "string" }`
- **Response**: `{ "message": "Password changed successfully" }`
- **Status Codes**: 200 (success), 400 (invalid old password), 401 (unauthorized)

### User Management

#### GET /api/users
- **Purpose**: List all users (admin only)
- **Authentication**: Required (Admin)
- **Query Parameters**: `?skip=0&limit=100&role=admin`
- **Response**: `{ "total": int, "users": [...] }`
- **Status Codes**: 200 (success), 403 (forbidden)

#### GET /api/users/{user_id}
- **Purpose**: Get user by ID
- **Authentication**: Required
- **Response**: User object
- **Status Codes**: 200 (success), 404 (not found)

#### POST /api/users
- **Purpose**: Create new user (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "prenom": "string", "email": "string", "role": "string", "login": "string", "password": "string" }`
- **Response**: Created user object
- **Status Codes**: 201 (created), 400 (validation error), 409 (duplicate)

#### PUT /api/users/{user_id}
- **Purpose**: Update user information
- **Authentication**: Required (Admin or self)
- **Request Body**: Partial user object
- **Response**: Updated user object
- **Status Codes**: 200 (success), 404 (not found), 403 (forbidden)

#### DELETE /api/users/{user_id}
- **Purpose**: Delete user (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content), 404 (not found), 403 (forbidden)

### Department Management

#### GET /api/departments
- **Purpose**: List all departments
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100`
- **Response**: `{ "total": int, "departments": [...] }`

#### GET /api/departments/{department_id}
- **Purpose**: Get department by ID with all related specialties
- **Authentication**: Required
- **Response**: Department object with specialties

#### POST /api/departments
- **Purpose**: Create new department (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string" }`
- **Response**: Created department object
- **Status Codes**: 201 (created), 409 (duplicate name)

#### PUT /api/departments/{department_id}
- **Purpose**: Update department
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string" }`
- **Response**: Updated department object

#### DELETE /api/departments/{department_id}
- **Purpose**: Delete department (admin only, cascade deletes specialties)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content), 409 (has related records)

### Specialty Management

#### GET /api/specialties
- **Purpose**: List all specialties
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&department_id=uuid`
- **Response**: `{ "total": int, "specialties": [...] }`

#### GET /api/specialties/{specialty_id}
- **Purpose**: Get specialty by ID with levels
- **Authentication**: Required
- **Response**: Specialty object with levels

#### POST /api/specialties
- **Purpose**: Create new specialty (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "id_departement": "uuid" }`
- **Response**: Created specialty object
- **Status Codes**: 201 (created)

#### PUT /api/specialties/{specialty_id}
- **Purpose**: Update specialty
- **Authentication**: Required (Admin)
- **Request Body**: Partial specialty object
- **Response**: Updated specialty object

#### DELETE /api/specialties/{specialty_id}
- **Purpose**: Delete specialty (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

### Level Management

#### GET /api/levels
- **Purpose**: List all levels
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&specialty_id=uuid`
- **Response**: `{ "total": int, "levels": [...] }`

#### GET /api/levels/{level_id}
- **Purpose**: Get level by ID with groups
- **Authentication**: Required
- **Response**: Level object with groups

#### POST /api/levels
- **Purpose**: Create new level (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "id_specialite": "uuid" }`
- **Response**: Created level object

#### PUT /api/levels/{level_id}
- **Purpose**: Update level
- **Authentication**: Required (Admin)
- **Response**: Updated level object

#### DELETE /api/levels/{level_id}
- **Purpose**: Delete level (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

### Group Management

#### GET /api/groups
- **Purpose**: List all groups
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&level_id=uuid`
- **Response**: `{ "total": int, "groups": [...] }`

#### GET /api/groups/{group_id}
- **Purpose**: Get group by ID with students
- **Authentication**: Required
- **Response**: Group object with students list

#### POST /api/groups
- **Purpose**: Create new group (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "id_niveau": "uuid" }`
- **Response**: Created group object

#### PUT /api/groups/{group_id}
- **Purpose**: Update group
- **Authentication**: Required (Admin)
- **Response**: Updated group object

#### DELETE /api/groups/{group_id}
- **Purpose**: Delete group (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

### Teacher Management

#### GET /api/teachers
- **Purpose**: List all teachers
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&department_id=uuid`
- **Response**: `{ "total": int, "teachers": [...] }`

#### GET /api/teachers/{teacher_id}
- **Purpose**: Get teacher by ID with subjects
- **Authentication**: Required
- **Response**: Teacher object with assigned subjects

#### POST /api/teachers
- **Purpose**: Create new teacher (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "prenom": "string", "email": "string", "cin": "string", "id_departement": "uuid" }`
- **Response**: Created teacher object
- **Status Codes**: 201 (created), 409 (duplicate CIN/email)

#### PUT /api/teachers/{teacher_id}
- **Purpose**: Update teacher
- **Authentication**: Required (Admin)
- **Request Body**: Partial teacher object
- **Response**: Updated teacher object

#### DELETE /api/teachers/{teacher_id}
- **Purpose**: Delete teacher (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

#### GET /api/teachers/{teacher_id}/schedule
- **Purpose**: Get teacher's schedule
- **Authentication**: Required
- **Query Parameters**: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`
- **Response**: List of schedule entries

### Student Management

#### GET /api/students
- **Purpose**: List all students
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&group_id=uuid&specialty_id=uuid`
- **Response**: `{ "total": int, "students": [...] }`

#### GET /api/students/{student_id}
- **Purpose**: Get student by ID with details
- **Authentication**: Required
- **Response**: Student object with group and specialty info

#### POST /api/students
- **Purpose**: Create new student (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "prenom": "string", "email": "string", "cin": "string", "id_groupe": "uuid", "id_specialite": "uuid" }`
- **Response**: Created student object
- **Status Codes**: 201 (created), 409 (duplicate CIN/email)

#### PUT /api/students/{student_id}
- **Purpose**: Update student information
- **Authentication**: Required (Admin)
- **Request Body**: Partial student object
- **Response**: Updated student object

#### DELETE /api/students/{student_id}
- **Purpose**: Delete student (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

#### GET /api/students/{student_id}/schedule
- **Purpose**: Get student's schedule via their group
- **Authentication**: Required (Student can only see own schedule)
- **Query Parameters**: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`
- **Response**: List of schedule entries

#### GET /api/students/{student_id}/absences
- **Purpose**: Get student's absence records
- **Authentication**: Required (Student can only see own absences)
- **Query Parameters**: `?skip=0&limit=100&status=pending`
- **Response**: `{ "total": int, "absences": [...] }`

### Subject Management

#### GET /api/subjects
- **Purpose**: List all subjects
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&level_id=uuid&teacher_id=uuid`
- **Response**: `{ "total": int, "subjects": [...] }`

#### GET /api/subjects/{subject_id}
- **Purpose**: Get subject by ID
- **Authentication**: Required
- **Response**: Subject object with teacher and level info

#### POST /api/subjects
- **Purpose**: Create new subject (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "nom": "string", "id_niveau": "uuid", "id_enseignant": "uuid" }`
- **Response**: Created subject object

#### PUT /api/subjects/{subject_id}
- **Purpose**: Update subject (e.g., reassign teacher)
- **Authentication**: Required (Admin)
- **Response**: Updated subject object

#### DELETE /api/subjects/{subject_id}
- **Purpose**: Delete subject (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

### Room Management

#### GET /api/rooms
- **Purpose**: List all rooms
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&type=lecture_hall`
- **Response**: `{ "total": int, "rooms": [...] }`

#### GET /api/rooms/{room_id}
- **Purpose**: Get room by ID
- **Authentication**: Required
- **Response**: Room object

#### POST /api/rooms
- **Purpose**: Create new room (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "code": "string", "type": "string", "capacite": int }`
- **Response**: Created room object
- **Status Codes**: 201 (created), 409 (duplicate code)

#### PUT /api/rooms/{room_id}
- **Purpose**: Update room
- **Authentication**: Required (Admin)
- **Response**: Updated room object

#### DELETE /api/rooms/{room_id}
- **Purpose**: Delete room (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

#### GET /api/rooms/{room_id}/availability
- **Purpose**: Check room availability
- **Authentication**: Required
- **Query Parameters**: `?date=YYYY-MM-DD&start_time=HH:MM&end_time=HH:MM`
- **Response**: `{ "available": boolean, "conflicts": [...] }`

### Schedule Management

#### GET /api/schedules
- **Purpose**: List schedule entries
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&group_id=uuid&teacher_id=uuid&room_id=uuid`
- **Response**: `{ "total": int, "schedules": [...] }`

#### GET /api/schedules/{schedule_id}
- **Purpose**: Get schedule entry by ID
- **Authentication**: Required
- **Response**: Schedule object with all related entities

#### POST /api/schedules
- **Purpose**: Create new schedule entry (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "date": "YYYY-MM-DD", "heure_debut": "HH:MM", "heure_fin": "HH:MM", "id_salle": "uuid", "id_matiere": "uuid", "id_groupe": "uuid", "id_enseignant": "uuid" }`
- **Response**: Created schedule object
- **Business Logic**: Validate no conflicts (room, teacher, group availability)
- **Status Codes**: 201 (created), 409 (conflict detected)

#### PUT /api/schedules/{schedule_id}
- **Purpose**: Update schedule entry
- **Authentication**: Required (Admin)
- **Request Body**: Partial schedule object
- **Response**: Updated schedule object
- **Business Logic**: Revalidate conflicts on update

#### DELETE /api/schedules/{schedule_id}
- **Purpose**: Delete schedule entry (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

#### POST /api/schedules/validate
- **Purpose**: Validate schedule entry for conflicts before creating
- **Authentication**: Required (Admin)
- **Request Body**: Schedule data
- **Response**: `{ "valid": boolean, "conflicts": [...] }`

### Absence Management

#### GET /api/absences
- **Purpose**: List absences
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&student_id=uuid&schedule_id=uuid&status=pending`
- **Response**: `{ "total": int, "absences": [...] }`

#### GET /api/absences/{absence_id}
- **Purpose**: Get absence by ID
- **Authentication**: Required
- **Response**: Absence object

#### POST /api/absences
- **Purpose**: Create absence record (teacher or admin)
- **Authentication**: Required (Teacher/Admin)
- **Request Body**: `{ "id_etudiant": "uuid", "id_emploi": "uuid", "motif": "string", "statut": "unjustified" }`
- **Response**: Created absence object
- **Status Codes**: 201 (created)

#### PUT /api/absences/{absence_id}
- **Purpose**: Update absence (e.g., justify absence)
- **Authentication**: Required (Teacher/Admin/Student for justification)
- **Request Body**: `{ "motif": "string", "statut": "justified" }`
- **Response**: Updated absence object

#### DELETE /api/absences/{absence_id}
- **Purpose**: Delete absence record (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

#### POST /api/absences/bulk
- **Purpose**: Create multiple absence records at once
- **Authentication**: Required (Teacher/Admin)
- **Request Body**: `{ "id_emploi": "uuid", "student_ids": ["uuid", ...] }`
- **Response**: `{ "created": int, "absences": [...] }`

### Event Management

#### GET /api/events
- **Purpose**: List events
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=100&start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&type=exam`
- **Response**: `{ "total": int, "events": [...] }`

#### GET /api/events/{event_id}
- **Purpose**: Get event by ID
- **Authentication**: Required
- **Response**: Event object

#### POST /api/events
- **Purpose**: Create new event (admin only)
- **Authentication**: Required (Admin)
- **Request Body**: `{ "titre": "string", "type": "string", "date": "YYYY-MM-DD", "description": "string" }`
- **Response**: Created event object

#### PUT /api/events/{event_id}
- **Purpose**: Update event
- **Authentication**: Required (Admin)
- **Response**: Updated event object

#### DELETE /api/events/{event_id}
- **Purpose**: Delete event (admin only)
- **Authentication**: Required (Admin)
- **Status Codes**: 204 (no content)

### Messaging

#### GET /api/messages
- **Purpose**: Get user's messages (inbox/sent)
- **Authentication**: Required
- **Query Parameters**: `?skip=0&limit=50&type=received&read=false`
- **Response**: `{ "total": int, "messages": [...] }`

#### GET /api/messages/{message_id}
- **Purpose**: Get message by ID and mark as read
- **Authentication**: Required
- **Response**: Message object

#### POST /api/messages
- **Purpose**: Send new message
- **Authentication**: Required
- **Request Body**: `{ "id_destinataire": "uuid", "contenu": "string" }`
- **Response**: Created message object
- **Status Codes**: 201 (created)

#### DELETE /api/messages/{message_id}
- **Purpose**: Delete message
- **Authentication**: Required
- **Status Codes**: 204 (no content)

#### GET /api/messages/conversations/{user_id}
- **Purpose**: Get conversation thread with specific user
- **Authentication**: Required
- **Response**: List of messages between current user and specified user

### CSV Import/Export

#### POST /api/csv/import/students
- **Purpose**: Bulk import students from CSV
- **Authentication**: Required (Admin)
- **Request**: Multipart form data with CSV file
- **CSV Format**: `cin,nom,prenom,email,id_groupe,id_specialite`
- **Response**: `{ "imported": int, "errors": [...] }`
- **Business Logic**: Validate all fields, skip duplicates, create user accounts

#### POST /api/csv/import/teachers
- **Purpose**: Bulk import teachers from CSV
- **Authentication**: Required (Admin)
- **Request**: Multipart form data with CSV file
- **CSV Format**: `cin,nom,prenom,email,id_departement`
- **Response**: `{ "imported": int, "errors": [...] }`
- **Business Logic**: Validate all fields, skip duplicates, create user accounts

#### GET /api/csv/export/students
- **Purpose**: Export all students to CSV
- **Authentication**: Required (Admin)
- **Query Parameters**: `?group_id=uuid&specialty_id=uuid`
- **Response**: CSV file download

#### GET /api/csv/export/teachers
- **Purpose**: Export all teachers to CSV
- **Authentication**: Required (Admin)
- **Query Parameters**: `?department_id=uuid`
- **Response**: CSV file download

#### GET /api/csv/export/absences
- **Purpose**: Export absence records to CSV
- **Authentication**: Required (Admin/Teacher)
- **Query Parameters**: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&student_id=uuid`
- **Response**: CSV file download

#### GET /api/csv/export/schedules
- **Purpose**: Export schedules to CSV
- **Authentication**: Required (Admin)
- **Query Parameters**: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&group_id=uuid`
- **Response**: CSV file download

### Analytics & Statistics

#### GET /api/analytics/dashboard
- **Purpose**: Get dashboard statistics overview
- **Authentication**: Required (Admin)
- **Response**: 
  ```json
  {
    "total_students": int,
    "total_teachers": int,
    "total_departments": int,
    "total_absences_today": int,
    "absence_rate_week": float,
    "room_occupation_rate": float
  }
  ```

#### GET /api/analytics/absences
- **Purpose**: Get absence statistics
- **Authentication**: Required (Admin/Teacher)
- **Query Parameters**: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&group_id=uuid&specialty_id=uuid`
- **Response**: 
  ```json
  {
    "total_absences": int,
    "by_status": {"justified": int, "unjustified": int, "pending": int},
    "by_student": [...],
    "by_subject": [...],
    "trend": [...]
  }
  ```

#### GET /api/analytics/rooms
- **Purpose**: Get room utilization statistics
- **Authentication**: Required (Admin)
- **Query Parameters**: `?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`
- **Response**: 
  ```json
  {
    "total_rooms": int,
    "occupation_rate": float,
    "by_room": [{"room": {...}, "usage_hours": float, "usage_rate": float}]
  }
  ```

#### GET /api/analytics/students/{student_id}
- **Purpose**: Get student performance analytics
- **Authentication**: Required (Admin/Teacher/Self)
- **Response**: 
  ```json
  {
    "total_absences": int,
    "absence_rate": float,
    "absences_by_subject": [...],
    "recent_absences": [...]
  }
  ```

## Business Logic Requirements

### Authentication & Authorization
1. **Password Hashing**: Use bcrypt with salt rounds >= 12
2. **JWT Tokens**: 
   - Access token expiry: 24 hours
   - Include user_id, role, and login in payload
3. **Role-Based Access Control**:
   - Admin: Full access to all endpoints
   - Teacher: Read access to students/schedules, write access to absences
   - Student: Read-only access to own information, schedule, and absences
   - Staff: Limited administrative access (define as needed)

### Schedule Conflict Detection
When creating/updating schedule entries, validate:
1. **Room Conflict**: No other class in same room at overlapping time
2. **Teacher Conflict**: Teacher not assigned to another class at same time
3. **Group Conflict**: Group not scheduled for another class at same time
4. **Time Validation**: End time must be after start time
5. **Business Hours**: Schedules only during university hours (e.g., 8:00-20:00)

### CSV Import Logic
1. **Validation**: Check all required fields before importing any record
2. **Duplicate Handling**: Skip records with duplicate CIN/email, log as error
3. **Transaction**: Import all or nothing (rollback on major errors)
4. **User Account Creation**: 
   - Auto-generate login from email prefix
   - Auto-generate temporary password (format: CIN + "Temp123!")
   - Assign appropriate role based on import type
5. **Error Reporting**: Return detailed list of failed records with reasons

### Absence Management
1. **Status Flow**: unjustified → pending (student submits reason) → justified (admin/teacher approves)
2. **Notifications**: Send notification to student when absence is recorded
3. **Validation**: Can only create absence for past or current schedule entries

### Message System
1. **Auto-read**: Mark message as read when retrieved by recipient
2. **Validation**: Cannot send message to self
3. **Filtering**: Users can only see their own sent/received messages

## Environment Variables (.env)
```
# Database
DATABASE_URL=postgresql://postgres:postgres@db:5432/university_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=university_db

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Application
DEBUG=True
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# Server
HOST=0.0.0.0
PORT=8000
```

## Docker Configuration

### Dockerfile (backend/Dockerfile)
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port
EXPOSE 8000

# Run migrations and start server
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]
```

### docker-compose.yml (root level)
```yaml
version: '3.8'

services:
  db:
    image: postgres:17
    container_name: university_db
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: university_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: university_backend
    environment:
      DATABASE_URL: postgresql://postgres:postgres@db:5432/university_db
      SECRET_KEY: your-secret-key-change-in-production
      DEBUG: "True"
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    volumes:
      - ./backend:/app
    command: sh -c "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

volumes:
  postgres_data:
```

## Python Dependencies (requirements.txt)
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy==2.0.25
alembic==1.13.1
psycopg2-binary==2.9.9
pydantic==2.5.3
pydantic-settings==2.1.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
python-dotenv==1.0.0
```

## Development Workflow

### Initial Setup
1. Create virtual environment: `python -m venv venv`
2. Activate: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and configure
5. Start Docker containers: `docker-compose up -d`
6. Run migrations: `alembic upgrade head`
7. Create initial admin user (via script or direct DB insert)

### Database Migrations
- Create migration: `alembic revision --autogenerate -m "description"`
- Apply migrations: `alembic upgrade head`
- Rollback: `alembic downgrade -1`

### Running the Application
- Development: `uvicorn app.main:app --reload`
- Production: Via Docker Compose

## Testing Strategy
1. Unit tests for services and utilities
2. Integration tests for API endpoints
3. Test database fixtures for consistent test data
4. Mock external dependencies
5. Test authentication and authorization
6. Test conflict detection logic
7. Test CSV import/export functionality

## Security Considerations
1. Never store passwords in plain text
2. Validate all user inputs
3. Use parameterized queries (ORM handles this)
4. Implement rate limiting on authentication endpoints
5. Use HTTPS in production
6. Sanitize file uploads (CSV)
7. Implement CORS properly
8. Log authentication attempts
9. Regular security audits

## Documentation Requirements
1. API documentation via FastAPI's automatic Swagger UI (`/docs`)
2. Alternative API docs via ReDoc (`/redoc`)
3. README.md with setup instructions
4. Separate API.md with detailed endpoint documentation for frontend developers
5. Database schema documentation
6. Code comments for complex business logic
7. Deployment guide

## Success Criteria
- All CRUD operations working for all entities
- Authentication and authorization properly implemented
- CSV import/export functioning correctly
- Schedule conflict detection working accurately
- No SQL injection vulnerabilities
- Proper error handling and meaningful error messages
- API response time < 200ms for most endpoints
- Comprehensive test coverage (> 80%)
- Complete API documentation
- Docker containers running smoothly
- Database migrations working correctly

## Future Enhancements (Out of Scope for Initial Backend)
- Email notifications
- SMS notifications
- QR code generation for attendance
- File upload for absence justifications
- Advanced analytics with charts
- Real-time messaging with WebSockets
- Mobile app support
- Calendar integration (iCal export)
- Automated report generation
- Machine learning for absence prediction
