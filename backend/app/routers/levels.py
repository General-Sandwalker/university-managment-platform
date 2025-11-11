from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.level import Level
from ..schemas.level import Level as LevelSchema, LevelCreate, LevelUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_levels(skip: int = 0, limit: int = 100, specialty_id: UUID = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Level)
    if specialty_id:
        query = query.filter(Level.id_specialite == specialty_id)
    total = query.count()
    levels = query.offset(skip).limit(limit).all()
    return {"total": total, "levels": levels}

@router.get("/{level_id}", response_model=LevelSchema)
async def get_level(level_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Level).filter(Level.id == level_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Level not found")
    return obj

@router.post("", response_model=LevelSchema, status_code=status.HTTP_201_CREATED)
async def create_level(data: LevelCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = Level(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{level_id}", response_model=LevelSchema)
async def update_level(level_id: UUID, data: LevelUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Level).filter(Level.id == level_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Level not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{level_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_level(level_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Level).filter(Level.id == level_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Level not found")
    db.delete(obj)
    db.commit()
    return None
