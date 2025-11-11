from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.student import Student
from ..schemas.student import Student as StudentSchema, StudentCreate, StudentUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_students(skip: int = 0, limit: int = 100, group_id: UUID = None, specialty_id: UUID = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Student)
    if group_id:
        query = query.filter(Student.id_groupe == group_id)
    if specialty_id:
        query = query.filter(Student.id_specialite == specialty_id)
    total = query.count()
    students = query.offset(skip).limit(limit).all()
    return {"total": total, "students": students}

@router.get("/{student_id}", response_model=StudentSchema)
async def get_student(student_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Student).filter(Student.id == student_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    return obj

@router.post("", response_model=StudentSchema, status_code=status.HTTP_201_CREATED)
async def create_student(data: StudentCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    existing = db.query(Student).filter((Student.cin == data.cin) | (Student.email == data.email)).first()
    if existing:
        raise HTTPException(status_code=409, detail="Student with this CIN or email already exists")
    obj = Student(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{student_id}", response_model=StudentSchema)
async def update_student(student_id: UUID, data: StudentUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Student).filter(Student.id == student_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(student_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Student).filter(Student.id == student_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(obj)
    db.commit()
    return None
