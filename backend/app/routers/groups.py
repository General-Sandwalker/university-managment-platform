from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.group import Group
from ..schemas.group import Group as GroupSchema, GroupCreate, GroupUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_groups(skip: int = 0, limit: int = 100, level_id: UUID = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Group)
    if level_id:
        query = query.filter(Group.id_niveau == level_id)
    total = query.count()
    groups = query.offset(skip).limit(limit).all()
    return {"total": total, "groups": groups}

@router.get("/{group_id}", response_model=GroupSchema)
async def get_group(group_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Group).filter(Group.id == group_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Group not found")
    return obj

@router.post("", response_model=GroupSchema, status_code=status.HTTP_201_CREATED)
async def create_group(data: GroupCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = Group(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{group_id}", response_model=GroupSchema)
async def update_group(group_id: UUID, data: GroupUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Group).filter(Group.id == group_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Group not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{group_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_group(group_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Group).filter(Group.id == group_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Group not found")
    db.delete(obj)
    db.commit()
    return None
