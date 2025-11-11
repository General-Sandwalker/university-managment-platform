from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class RoomBase(BaseModel):
    code: str
    type: str
    capacite: int


class RoomCreate(RoomBase):
    pass


class RoomUpdate(BaseModel):
    code: Optional[str] = None
    type: Optional[str] = None
    capacite: Optional[int] = None


class Room(RoomBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class RoomAvailability(BaseModel):
    available: bool
    conflicts: list = []
