from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.specialty import Specialty
from ..schemas.specialty import Specialty as SpecialtySchema, SpecialtyCreate, SpecialtyUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_specialties(skip: int = 0, limit: int = 100, department_id: UUID = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Specialty)
    if department_id:
        query = query.filter(Specialty.id_departement == department_id)
    total = query.count()
    specialties = query.offset(skip).limit(limit).all()
    return {"total": total, "specialties": specialties}

@router.get("/{specialty_id}", response_model=SpecialtySchema)
async def get_specialty(specialty_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Specialty).filter(Specialty.id == specialty_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Specialty not found")
    return obj

@router.post("", response_model=SpecialtySchema, status_code=status.HTTP_201_CREATED)
async def create_specialty(data: SpecialtyCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = Specialty(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{specialty_id}", response_model=SpecialtySchema)
async def update_specialty(specialty_id: UUID, data: SpecialtyUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Specialty).filter(Specialty.id == specialty_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Specialty not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{specialty_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_specialty(specialty_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Specialty).filter(Specialty.id == specialty_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Specialty not found")
    db.delete(obj)
    db.commit()
    return None
