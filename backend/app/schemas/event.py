from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date
from uuid import UUID


class EventBase(BaseModel):
    titre: str
    type: str
    date: date
    description: Optional[str] = None


class EventCreate(EventBase):
    pass


class EventUpdate(BaseModel):
    titre: Optional[str] = None
    type: Optional[str] = None
    date: Optional[date] = None
    description: Optional[str] = None


class Event(EventBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
