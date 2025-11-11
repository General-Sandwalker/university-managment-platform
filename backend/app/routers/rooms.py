from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.room import Room
from ..schemas.room import Room as RoomSchema, RoomCreate, RoomUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_rooms(skip: int = 0, limit: int = 100, room_type: str = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    query = db.query(Room)
    if room_type:
        query = query.filter(Room.type == room_type)
    total = query.count()
    rooms = query.offset(skip).limit(limit).all()
    return {"total": total, "rooms": rooms}

@router.get("/{room_id}", response_model=RoomSchema)
async def get_room(room_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Room).filter(Room.id == room_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Room not found")
    return obj

@router.post("", response_model=RoomSchema, status_code=status.HTTP_201_CREATED)
async def create_room(data: RoomCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    existing = db.query(Room).filter(Room.code == data.code).first()
    if existing:
        raise HTTPException(status_code=409, detail="Room with this code already exists")
    obj = Room(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{room_id}", response_model=RoomSchema)
async def update_room(room_id: UUID, data: RoomUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Room).filter(Room.id == room_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Room not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{room_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_room(room_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Room).filter(Room.id == room_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Room not found")
    db.delete(obj)
    db.commit()
    return None
