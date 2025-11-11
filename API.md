# University Management Platform - API Documentation

**Base URL**: `http://localhost:8000/api`

**Version**: 1.0.0

## Table of Contents

1. [Authentication](#authentication)
2. [Users](#users)
3. [Departments](#departments)
4. [Specialties](#specialties)
5. [Levels](#levels)
6. [Groups](#groups)
7. [Teachers](#teachers)
8. [Students](#students)
9. [Subjects](#subjects)
10. [Rooms](#rooms)
11. [Schedules](#schedules)
12. [Absences](#absences)
13. [Events](#events)
14. [Messages](#messages)
15. [CSV Operations](#csv-operations)
16. [Error Handling](#error-handling)
17. [Response Formats](#response-formats)

---

## Authentication

All endpoints (except login) require a valid JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

### POST /auth/login

Authenticate user and obtain JWT token.

**Request Body:**
```json
{
  "login": "string",
  "password": "string"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Errors:**
- `401 Unauthorized`: Invalid credentials

---

### GET /auth/me

Get current authenticated user's information.

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "nom": "string",
  "prenom": "string",
  "email": "string",
  "role": "admin|teacher|student|staff",
  "login": "string"
}
```

---

### POST /auth/change-password

Change user's password.

**Request Body:**
```json
{
  "old_password": "string",
  "new_password": "string"
}
```

**Response:** `200 OK`
```json
{
  "message": "Password changed successfully"
}
```

**Errors:**
- `400 Bad Request`: Incorrect old password

---

## Users

**Required Role:** Admin (unless specified otherwise)

### GET /users

List all users with pagination and filtering.

**Query Parameters:**
- `skip`: int (default: 0)
- `limit`: int (default: 100)
- `role`: string (filter by role)

**Response:** `200 OK`
```json
{
  "total": 150,
  "users": [
    {
      "id": "uuid",
      "nom": "string",
      "prenom": "string",
      "email": "string",
      "role": "string",
      "login": "string",
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### GET /users/{user_id}

Get user by ID.

**Path Parameters:**
- `user_id`: UUID

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "nom": "string",
  "prenom": "string",
  "email": "string",
  "role": "string",
  "login": "string"
}
```

**Errors:**
- `404 Not Found`: User not found

---

### POST /users

Create new user.

**Request Body:**
```json
{
  "nom": "string",
  "prenom": "string",
  "email": "user@example.com",
  "role": "admin|teacher|student|staff",
  "login": "string",
  "password": "string"
}
```

**Response:** `201 Created`
```json
{
  "id": "uuid",
  "nom": "string",
  "prenom": "string",
  "email": "string",
  "role": "string",
  "login": "string"
}
```

**Errors:**
- `409 Conflict`: User with login or email already exists

---

### PUT /users/{user_id}

Update user information. Admin can update anyone, users can update themselves.

**Request Body:**
```json
{
  "nom": "string (optional)",
  "prenom": "string (optional)",
  "email": "string (optional)",
  "role": "string (optional)"
}
```

**Response:** `200 OK`

---

### DELETE /users/{user_id}

Delete user.

**Response:** `204 No Content`

---

## Departments

### GET /departments

List all departments.

**Query Parameters:**
- `skip`: int (default: 0)
- `limit`: int (default: 100)

**Response:** `200 OK`
```json
{
  "total": 10,
  "departments": [
    {
      "id": "uuid",
      "nom": "Computer Science",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### GET /departments/{department_id}

Get department by ID.

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "nom": "Computer Science",
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

### POST /departments

Create new department (Admin only).

**Request Body:**
```json
{
  "nom": "string"
}
```

**Response:** `201 Created`

**Errors:**
- `409 Conflict`: Department with this name already exists

---

### PUT /departments/{department_id}

Update department (Admin only).

**Request Body:**
```json
{
  "nom": "string"
}
```

**Response:** `200 OK`

---

### DELETE /departments/{department_id}

Delete department (Admin only).

**Response:** `204 No Content`

---

## Specialties

### GET /specialties

List all specialties.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `department_id`: UUID (filter by department)

**Response:** `200 OK`
```json
{
  "total": 25,
  "specialties": [
    {
      "id": "uuid",
      "nom": "Software Engineering",
      "id_departement": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /specialties

Create new specialty (Admin only).

**Request Body:**
```json
{
  "nom": "string",
  "id_departement": "uuid"
}
```

**Response:** `201 Created`

---

## Levels

### GET /levels

List all levels.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `specialty_id`: UUID (filter by specialty)

**Response:** `200 OK`
```json
{
  "total": 50,
  "levels": [
    {
      "id": "uuid",
      "nom": "L1",
      "id_specialite": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /levels

Create new level (Admin only).

**Request Body:**
```json
{
  "nom": "L1|L2|L3|M1|M2",
  "id_specialite": "uuid"
}
```

**Response:** `201 Created`

---

## Groups

### GET /groups

List all groups.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `level_id`: UUID (filter by level)

**Response:** `200 OK`
```json
{
  "total": 30,
  "groups": [
    {
      "id": "uuid",
      "nom": "Group A",
      "id_niveau": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /groups

Create new group (Admin only).

**Request Body:**
```json
{
  "nom": "string",
  "id_niveau": "uuid"
}
```

**Response:** `201 Created`

---

## Teachers

### GET /teachers

List all teachers.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `department_id`: UUID (filter by department)

**Response:** `200 OK`
```json
{
  "total": 100,
  "teachers": [
    {
      "id": "uuid",
      "nom": "string",
      "prenom": "string",
      "email": "string",
      "cin": "string",
      "id_departement": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### GET /teachers/{teacher_id}

Get teacher by ID.

**Response:** `200 OK`

---

### POST /teachers

Create new teacher (Admin only).

**Request Body:**
```json
{
  "nom": "string",
  "prenom": "string",
  "email": "string",
  "cin": "string",
  "id_departement": "uuid"
}
```

**Response:** `201 Created`

**Errors:**
- `409 Conflict`: Teacher with this CIN or email already exists

---

### PUT /teachers/{teacher_id}

Update teacher (Admin only).

**Request Body:**
```json
{
  "nom": "string (optional)",
  "prenom": "string (optional)",
  "email": "string (optional)",
  "cin": "string (optional)",
  "id_departement": "uuid (optional)"
}
```

**Response:** `200 OK`

---

### DELETE /teachers/{teacher_id}

Delete teacher (Admin only).

**Response:** `204 No Content`

---

## Students

### GET /students

List all students.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `group_id`: UUID (filter by group)
- `specialty_id`: UUID (filter by specialty)

**Response:** `200 OK`
```json
{
  "total": 500,
  "students": [
    {
      "id": "uuid",
      "nom": "string",
      "prenom": "string",
      "email": "string",
      "cin": "string",
      "id_groupe": "uuid",
      "id_specialite": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### GET /students/{student_id}

Get student by ID.

**Response:** `200 OK`

---

### POST /students

Create new student (Admin only).

**Request Body:**
```json
{
  "nom": "string",
  "prenom": "string",
  "email": "string",
  "cin": "string",
  "id_groupe": "uuid (optional)",
  "id_specialite": "uuid"
}
```

**Response:** `201 Created`

**Errors:**
- `409 Conflict`: Student with this CIN or email already exists

---

### PUT /students/{student_id}

Update student (Admin only).

**Response:** `200 OK`

---

### DELETE /students/{student_id}

Delete student (Admin only).

**Response:** `204 No Content`

---

## Subjects

### GET /subjects

List all subjects.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `level_id`: UUID (filter by level)
- `teacher_id`: UUID (filter by teacher)

**Response:** `200 OK`
```json
{
  "total": 75,
  "subjects": [
    {
      "id": "uuid",
      "nom": "Algorithms",
      "id_niveau": "uuid",
      "id_enseignant": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /subjects

Create new subject (Admin only).

**Request Body:**
```json
{
  "nom": "string",
  "id_niveau": "uuid",
  "id_enseignant": "uuid"
}
```

**Response:** `201 Created`

---

## Rooms

### GET /rooms

List all rooms.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `room_type`: string (filter by type)

**Response:** `200 OK`
```json
{
  "total": 50,
  "rooms": [
    {
      "id": "uuid",
      "code": "A101",
      "type": "lecture_hall|lab|office",
      "capacite": 50,
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /rooms

Create new room (Admin only).

**Request Body:**
```json
{
  "code": "string",
  "type": "lecture_hall|lab|office",
  "capacite": 50
}
```

**Response:** `201 Created`

**Errors:**
- `409 Conflict`: Room with this code already exists

---

## Schedules

### GET /schedules

List schedule entries with filtering.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `start_date`: date (YYYY-MM-DD)
- `end_date`: date (YYYY-MM-DD)
- `group_id`: UUID
- `teacher_id`: UUID
- `room_id`: UUID

**Response:** `200 OK`
```json
{
  "total": 200,
  "schedules": [
    {
      "id": "uuid",
      "date": "2024-01-15",
      "heure_debut": "08:00:00",
      "heure_fin": "10:00:00",
      "id_salle": "uuid",
      "id_matiere": "uuid",
      "id_groupe": "uuid",
      "id_enseignant": "uuid",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /schedules

Create new schedule entry (Admin only).

**Request Body:**
```json
{
  "date": "2024-01-15",
  "heure_debut": "08:00:00",
  "heure_fin": "10:00:00",
  "id_salle": "uuid",
  "id_matiere": "uuid",
  "id_groupe": "uuid",
  "id_enseignant": "uuid"
}
```

**Response:** `201 Created`

**Errors:**
- `409 Conflict`: Schedule conflicts detected (room/teacher/group already booked)

---

### POST /schedules/validate

Validate schedule entry for conflicts without creating it (Admin only).

**Request Body:**
```json
{
  "date": "2024-01-15",
  "heure_debut": "08:00:00",
  "heure_fin": "10:00:00",
  "id_salle": "uuid",
  "id_matiere": "uuid",
  "id_groupe": "uuid",
  "id_enseignant": "uuid"
}
```

**Response:** `200 OK`
```json
{
  "valid": true,
  "conflicts": []
}
```

Or if conflicts exist:
```json
{
  "valid": false,
  "conflicts": [
    "Room is already booked for this time slot",
    "Teacher is already scheduled for another class at this time"
  ]
}
```

---

## Absences

### GET /absences

List absences with filtering.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `student_id`: UUID
- `schedule_id`: UUID
- `status_filter`: string (justified|unjustified|pending)

**Response:** `200 OK`
```json
{
  "total": 150,
  "absences": [
    {
      "id": "uuid",
      "id_etudiant": "uuid",
      "id_emploi": "uuid",
      "motif": "string (nullable)",
      "statut": "justified|unjustified|pending",
      "created_at": "2024-01-01T00:00:00Z",
      "updated_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /absences

Create absence record (Teacher/Admin only).

**Request Body:**
```json
{
  "id_etudiant": "uuid",
  "id_emploi": "uuid",
  "motif": "string (optional)",
  "statut": "unjustified (default)"
}
```

**Response:** `201 Created`

---

### POST /absences/bulk

Create multiple absence records at once (Teacher/Admin only).

**Request Body:**
```json
{
  "id_emploi": "uuid",
  "student_ids": ["uuid1", "uuid2", "uuid3"]
}
```

**Response:** `200 OK`
```json
{
  "created": 3,
  "absences": [...]
}
```

---

### PUT /absences/{absence_id}

Update absence (e.g., justify absence).

**Request Body:**
```json
{
  "motif": "string (optional)",
  "statut": "justified|unjustified|pending (optional)"
}
```

**Response:** `200 OK`

---

## Events

### GET /events

List events with filtering.

**Query Parameters:**
- `skip`: int
- `limit`: int
- `start_date`: date (YYYY-MM-DD)
- `end_date`: date (YYYY-MM-DD)
- `event_type`: string

**Response:** `200 OK`
```json
{
  "total": 50,
  "events": [
    {
      "id": "uuid",
      "titre": "Final Exams",
      "type": "exam|holiday|meeting",
      "date": "2024-01-15",
      "description": "string (nullable)",
      "created_at": "2024-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /events

Create new event (Admin only).

**Request Body:**
```json
{
  "titre": "string",
  "type": "string",
  "date": "2024-01-15",
  "description": "string (optional)"
}
```

**Response:** `201 Created`

---

## Messages

### GET /messages

Get user's messages.

**Query Parameters:**
- `skip`: int (default: 0)
- `limit`: int (default: 50)
- `type_filter`: string (received|sent, default: received)
- `read`: boolean (filter by read status)

**Response:** `200 OK`
```json
{
  "total": 25,
  "messages": [
    {
      "id": "uuid",
      "id_expediteur": "uuid",
      "id_destinataire": "uuid",
      "contenu": "string",
      "date": "2024-01-01T12:00:00Z",
      "read": false,
      "created_at": "2024-01-01T12:00:00Z"
    }
  ]
}
```

---

### GET /messages/conversations/{user_id}

Get conversation thread with specific user.

**Response:** `200 OK` - Array of messages

---

### GET /messages/{message_id}

Get message by ID and mark as read.

**Response:** `200 OK`

---

### POST /messages

Send new message.

**Request Body:**
```json
{
  "id_destinataire": "uuid",
  "contenu": "string"
}
```

**Response:** `201 Created`

**Errors:**
- `400 Bad Request`: Cannot send message to yourself

---

### DELETE /messages/{message_id}

Delete message.

**Response:** `204 No Content`

---

## CSV Operations

**Required Role:** Admin

### POST /csv/import/students

Import students from CSV file.

**Request:**
- Content-Type: `multipart/form-data`
- Field: `file` (CSV file)

**CSV Format:**
```csv
cin,nom,prenom,email,id_groupe,id_specialite
ABC123,Doe,John,john@example.com,uuid,uuid
```

**Response:** `200 OK`
```json
{
  "imported": 50,
  "errors": []
}
```

Or with errors:
```json
{
  "imported": 45,
  "errors": [
    "Row 5: Student with CIN ABC123 already exists",
    "Row 12: Invalid UUID for id_groupe"
  ]
}
```

---

### POST /csv/import/teachers

Import teachers from CSV file.

**CSV Format:**
```csv
cin,nom,prenom,email,id_departement
XYZ789,Smith,Jane,jane@example.com,uuid
```

**Response:** `200 OK` (same format as students)

---

### GET /csv/export/students

Export students to CSV file.

**Query Parameters:**
- `group_id`: UUID (optional)
- `specialty_id`: UUID (optional)

**Response:** `200 OK`
- Content-Type: `text/csv`
- Attachment: `students.csv`

---

### GET /csv/export/teachers

Export teachers to CSV file.

**Query Parameters:**
- `department_id`: UUID (optional)

**Response:** `200 OK`
- Content-Type: `text/csv`
- Attachment: `teachers.csv`

---

## Error Handling

### Standard Error Response

```json
{
  "detail": "Error message"
}
```

### HTTP Status Codes

- `200 OK`: Successful request
- `201 Created`: Resource created successfully
- `204 No Content`: Successful deletion
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Authentication required or failed
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `409 Conflict`: Resource conflict (e.g., duplicate)
- `422 Unprocessable Entity`: Validation error
- `500 Internal Server Error`: Server error

---

## Response Formats

### List Response
```json
{
  "total": int,
  "items": [...]
}
```

### Single Resource Response
```json
{
  "id": "uuid",
  ...fields
}
```

### Success Message
```json
{
  "message": "string"
}
```

---

## Notes for Frontend Developers

1. **Authentication**: Store the JWT token securely (e.g., httpOnly cookie or secure storage). Include it in all API requests.

2. **UUIDs**: All IDs are UUIDs (RFC 4122). Use UUID libraries in your frontend.

3. **Dates**: All dates follow ISO 8601 format:
   - Date only: `YYYY-MM-DD`
   - DateTime: `YYYY-MM-DDTHH:MM:SSZ`
   - Time only: `HH:MM:SS`

4. **Pagination**: Use `skip` and `limit` query parameters for pagination.

5. **Filtering**: Most list endpoints support filtering via query parameters.

6. **CORS**: Configured for `http://localhost:3000` and `http://localhost:5173` by default.

7. **Real-time Updates**: Consider implementing polling or WebSockets for real-time features.

8. **File Uploads**: Use `multipart/form-data` for CSV imports.

9. **Error Handling**: Always check for error responses and handle them appropriately.

10. **Role-Based UI**: Adjust UI based on user role from `/auth/me` endpoint.

---

## Example Frontend Usage

### Login Flow
```javascript
// 1. Login
const response = await fetch('http://localhost:8000/api/auth/login', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ login: 'admin', password: 'password' })
});
const { access_token } = await response.json();

// 2. Store token
localStorage.setItem('token', access_token);

// 3. Use token for subsequent requests
const students = await fetch('http://localhost:8000/api/students', {
  headers: { 'Authorization': `Bearer ${access_token}` }
});
```

### Create Resource
```javascript
const newStudent = await fetch('http://localhost:8000/api/students', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  },
  body: JSON.stringify({
    nom: 'Doe',
    prenom: 'John',
    email: 'john@example.com',
    cin: 'ABC123',
    id_specialite: 'uuid-here'
  })
});
```

### Upload CSV
```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);

const result = await fetch('http://localhost:8000/api/csv/import/students', {
  method: 'POST',
  headers: { 'Authorization': `Bearer ${token}` },
  body: formData
});
```

---

For more details and interactive testing, visit the Swagger UI at `http://localhost:8000/docs` when the backend is running.
