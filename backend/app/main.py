from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings

# Import routers (will be created later)
from .routers import (
    auth,
    users,
    departments,
    specialties,
    levels,
    groups,
    teachers,
    students,
    subjects,
    rooms,
    schedules,
    absences,
    events,
    messages,
    csv_import,
)

# Create FastAPI app
app = FastAPI(
    title="University Management Platform API",
    description="Backend API for managing university operations including students, teachers, schedules, absences, and more.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/users", tags=["Users"])
app.include_router(departments.router, prefix="/api/departments", tags=["Departments"])
app.include_router(specialties.router, prefix="/api/specialties", tags=["Specialties"])
app.include_router(levels.router, prefix="/api/levels", tags=["Levels"])
app.include_router(groups.router, prefix="/api/groups", tags=["Groups"])
app.include_router(teachers.router, prefix="/api/teachers", tags=["Teachers"])
app.include_router(students.router, prefix="/api/students", tags=["Students"])
app.include_router(subjects.router, prefix="/api/subjects", tags=["Subjects"])
app.include_router(rooms.router, prefix="/api/rooms", tags=["Rooms"])
app.include_router(schedules.router, prefix="/api/schedules", tags=["Schedules"])
app.include_router(absences.router, prefix="/api/absences", tags=["Absences"])
app.include_router(events.router, prefix="/api/events", tags=["Events"])
app.include_router(messages.router, prefix="/api/messages", tags=["Messages"])
app.include_router(csv_import.router, prefix="/api/csv", tags=["CSV Import/Export"])


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "University Management Platform API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}
