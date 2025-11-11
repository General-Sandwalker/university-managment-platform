# 🎓 University Management Platform

A comprehensive, full-stack university management system built with **FastAPI** (backend), **SvelteKit** (frontend), and **PostgreSQL** (database). Fully containerized with **Docker** for easy deployment.

## ✨ Features

- 🔐 **Authentication**: JWT-based auth with role-based access control (Admin, Teacher, Student, Staff)
- 👥 **User Management**: Complete CRUD for students, teachers, and staff
- 🏢 **Academic Structure**: Departments → Specialties → Levels → Groups hierarchy
- 📅 **Schedule Management**: Calendar view with conflict detection
- 📋 **Absence Tracking**: Record, justify, and manage student absences
- 📚 **Subject & Room Management**: Track courses and facilities
- 💬 **Messaging System**: Internal communication between users
- 📊 **CSV Import/Export**: Bulk student and teacher data management
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🐳 **Docker Ready**: One-command deployment

## 🚀 Quick Start (2 Minutes!)

### Prerequisites
- Docker & Docker Compose installed
- Ports 5173, 8000, and 5432 available

### Start the Platform

```bash
# Clone or navigate to the project
cd university-managment-platform

# Start all services (database, backend, frontend)
docker-compose up -d

# Create admin user
docker-compose exec backend python create_admin.py

# Access the platform
# Frontend: http://localhost:5173
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Default Login
```
Login: admin
Password: Admin123!
```

**🎉 Done! Start managing your university!**

## 📊 Architecture

```
┌─────────────────────────────────────────────────────┐
│               University Management                  │
├─────────────────────────────────────────────────────┤
│                                                       │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────┐ │
│  │  Frontend   │  │   Backend    │  │  Database  │ │
│  │  SvelteKit  │→ │   FastAPI    │→ │ PostgreSQL │ │
│  │    :5173    │  │    :8000     │  │   :5432    │ │
│  └─────────────┘  └──────────────┘  └────────────┘ │
│                                                       │
└─────────────────────────────────────────────────────┘
```

## 🛠️ Tech Stack

### Backend
- **FastAPI 0.109.0**: Modern Python web framework
- **PostgreSQL 17**: Relational database
- **SQLAlchemy 2.0**: ORM
- **Alembic**: Database migrations
- **Pydantic**: Data validation
- **JWT**: Authentication
- **Docker**: Containerization

### Frontend
- **SvelteKit**: Modern web framework
- **TypeScript**: Type safety
- **Axios**: HTTP client
- **Vite**: Build tool
- **CSS**: Responsive design

## 📁 Project Structure

```
university-managment-platform/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── models/            # 13 database models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── routers/           # 15 API routers (70+ endpoints)
│   │   ├── services/          # Business logic
│   │   └── utils/             # Utilities (auth, security)
│   ├── alembic/               # Database migrations
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env
├── frontend/                   # SvelteKit frontend
│   ├── src/
│   │   ├── lib/               # API client, stores, components
│   │   └── routes/            # Pages and layouts
│   ├── package.json
│   ├── Dockerfile
│   └── .env
├── docker-compose.yml         # Container orchestration
├── SETUP-GUIDE.md            # Detailed setup instructions
├── API.md                     # Complete API documentation
└── README.md                  # This file
```

## 🎯 Key Features

### For Administrators
- ✅ Manage all entities (users, departments, students, teachers)
- ✅ CSV import/export for bulk operations
- ✅ Complete system configuration
- ✅ User role management

### For Teachers
- ✅ View teaching schedule
- ✅ Record student absences
- ✅ Access student information
- ✅ Internal messaging

### For Students
- ✅ View class schedule
- ✅ Track absences
- ✅ View grades and events
- ✅ Message teachers and staff

## 📚 Documentation

- **[SETUP-GUIDE.md](SETUP-GUIDE.md)** - Complete setup and deployment guide
- **[API.md](API.md)** - Full API documentation (70+ endpoints)
- **[backend/README.md](backend/README.md)** - Backend development guide
- **[frontend/README.md](frontend/README.md)** - Frontend development guide
- **[PROJECT-SUMMARY.md](PROJECT-SUMMARY.md)** - Detailed feature list
- **[QUICK-REFERENCE.md](QUICK-REFERENCE.md)** - Commands and tips
- **[backend-prompt.md](backend-prompt.md)** - Technical specifications

## 🔧 Configuration

### Ports
- **Frontend**: 5173
- **Backend**: 8000
- **Database**: 5432

### Environment Variables

Backend (`.env`):
```env
DATABASE_URL=postgresql://postgres:postgres@db:5432/university_db
SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=1440
```

Frontend (`.env`):
```env
PUBLIC_API_URL=http://localhost:8000
VITE_API_URL=http://localhost:8000
```

## 🐳 Docker Commands

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Restart a service
docker-compose restart backend

# Create admin user
docker-compose exec backend python create_admin.py

# Database backup
docker-compose exec db pg_dump -U postgres university_db > backup.sql

# Database restore
docker-compose exec -T db psql -U postgres university_db < backup.sql
```

## 💻 Local Development

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 🗄️ Database Schema

13 interconnected tables:
- **User**: Authentication and base user info
- **Department**: Academic departments
- **Specialty**: Specializations within departments
- **Level**: Academic levels (1st year, 2nd year, etc.)
- **Group**: Class groups
- **Student**: Student information
- **Teacher**: Teacher information
- **Subject**: Courses
- **Room**: Classrooms and facilities
- **Schedule**: Class schedules
- **Absence**: Absence records
- **Event**: University events
- **Message**: Internal messaging

## 📊 API Endpoints

### Authentication
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Get current user
- `POST /api/auth/change-password` - Change password

### Management (CRUD for all)
- `/api/departments` - Departments
- `/api/specialties` - Specialties
- `/api/levels` - Levels
- `/api/groups` - Groups
- `/api/students` - Students
- `/api/teachers` - Teachers
- `/api/subjects` - Subjects
- `/api/rooms` - Rooms
- `/api/schedules` - Schedules
- `/api/absences` - Absences
- `/api/events` - Events
- `/api/messages` - Messages

### Bulk Operations
- `POST /api/csv/import/students` - Import students CSV
- `POST /api/csv/import/teachers` - Import teachers CSV
- `GET /api/csv/export/students` - Export students CSV
- `GET /api/csv/export/teachers` - Export teachers CSV

**See [API.md](API.md) for complete documentation.**

## 🔐 Security

- JWT authentication with 24-hour token expiry
- BCrypt password hashing (12 rounds)
- Role-based access control
- CORS protection
- SQL injection prevention (SQLAlchemy ORM)
- XSS protection

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm run test

# API testing
# Use http://localhost:8000/docs for interactive testing
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Change ports in docker-compose.yml
frontend:
  ports:
    - "3000:5173"  # Use port 3000 instead
```

### Cannot Login
```bash
# Recreate admin user
docker-compose exec backend python create_admin.py
```

### Database Issues
```bash
# Reset database
docker-compose down -v
docker-compose up -d
docker-compose exec backend python create_admin.py
```

**See [SETUP-GUIDE.md](SETUP-GUIDE.md) for more troubleshooting.**

## 📈 Usage Flow

1. **Login** as admin (admin/Admin123!)
2. **Create** departments and specialties
3. **Import** students and teachers via CSV
4. **Create** class schedules
5. **Track** student absences
6. **Use** messaging for communication
7. **Export** data for reports

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is for educational purposes as part of a university management system.

## 🆘 Support

- **Documentation**: Check the docs folder
- **Issues**: Report bugs in the issue tracker
- **API Docs**: http://localhost:8000/docs

## 🎓 Project Info

**Created for**: University Professor's Management System
**Tech Stack**: FastAPI + SvelteKit + PostgreSQL
**Deployment**: Docker + Docker Compose
**Database**: 13 tables, 70+ API endpoints
**Authentication**: JWT with role-based access

---

## 🚀 Getting Started Checklist

- [ ] Install Docker and Docker Compose
- [ ] Clone/download the project
- [ ] Run `docker-compose up -d`
- [ ] Create admin user: `docker-compose exec backend python create_admin.py`
- [ ] Access frontend: http://localhost:5173
- [ ] Login with admin/Admin123!
- [ ] Read [SETUP-GUIDE.md](SETUP-GUIDE.md) for detailed instructions
- [ ] Read [API.md](API.md) for API reference
- [ ] Start managing your university! 🎉

---

**Built with ❤️ for University Management**

**Happy Coding! 🎓📚**
