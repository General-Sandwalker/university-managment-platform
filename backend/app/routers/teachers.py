from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.teacher import Teacher
from ..schemas.teacher import Teacher as TeacherSchema, TeacherCreate, TeacherUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_teachers(skip: int = 0, limit: int = 100, department_id: UUID = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Teacher)
    if department_id:
        query = query.filter(Teacher.id_departement == department_id)
    total = query.count()
    teachers = query.offset(skip).limit(limit).all()
    return {"total": total, "teachers": teachers}

@router.get("/{teacher_id}", response_model=TeacherSchema)
async def get_teacher(teacher_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return obj

@router.post("", response_model=TeacherSchema, status_code=status.HTTP_201_CREATED)
async def create_teacher(data: TeacherCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    existing = db.query(Teacher).filter((Teacher.cin == data.cin) | (Teacher.email == data.email)).first()
    if existing:
        raise HTTPException(status_code=409, detail="Teacher with this CIN or email already exists")
    obj = Teacher(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{teacher_id}", response_model=TeacherSchema)
async def update_teacher(teacher_id: UUID, data: TeacherUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Teacher not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{teacher_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_teacher(teacher_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Teacher not found")
    db.delete(obj)
    db.commit()
    return None
