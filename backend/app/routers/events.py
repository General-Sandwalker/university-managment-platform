from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from datetime import date
from ..database import get_db
from ..models.event import Event
from ..schemas.event import Event as EventSchema, EventCreate, EventUpdate
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_events(
    skip: int = 0, limit: int = 100, start_date: date = None, end_date: date = None,
    event_type: str = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    query = db.query(Event)
    if start_date:
        query = query.filter(Event.date >= start_date)
    if end_date:
        query = query.filter(Event.date <= end_date)
    if event_type:
        query = query.filter(Event.type == event_type)
    
    total = query.count()
    events = query.offset(skip).limit(limit).all()
    return {"total": total, "events": events}

@router.get("/{event_id}", response_model=EventSchema)
async def get_event(event_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Event).filter(Event.id == event_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Event not found")
    return obj

@router.post("", response_model=EventSchema, status_code=status.HTTP_201_CREATED)
async def create_event(data: EventCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = Event(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{event_id}", response_model=EventSchema)
async def update_event(event_id: UUID, data: EventUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Event).filter(Event.id == event_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Event not found")
    
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_event(event_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Event).filter(Event.id == event_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Event not found")
    db.delete(obj)
    db.commit()
    return None
