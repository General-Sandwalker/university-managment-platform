from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.subject import Subject
from ..schemas.subject import Subject as SubjectSchema, SubjectCreate, SubjectUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_subjects(skip: int = 0, limit: int = 100, level_id: UUID = None, teacher_id: UUID = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Subject)
    if level_id:
        query = query.filter(Subject.id_niveau == level_id)
    if teacher_id:
        query = query.filter(Subject.id_enseignant == teacher_id)
    total = query.count()
    subjects = query.offset(skip).limit(limit).all()
    return {"total": total, "subjects": subjects}

@router.get("/{subject_id}", response_model=SubjectSchema)
async def get_subject(subject_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Subject).filter(Subject.id == subject_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Subject not found")
    return obj

@router.post("", response_model=SubjectSchema, status_code=status.HTTP_201_CREATED)
async def create_subject(data: SubjectCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = Subject(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{subject_id}", response_model=SubjectSchema)
async def update_subject(subject_id: UUID, data: SubjectUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Subject).filter(Subject.id == subject_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Subject not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{subject_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subject(subject_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Subject).filter(Subject.id == subject_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Subject not found")
    db.delete(obj)
    db.commit()
    return None
