from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class GroupBase(BaseModel):
    nom: str
    id_niveau: UUID


class GroupCreate(GroupBase):
    pass


class GroupUpdate(BaseModel):
    nom: Optional[str] = None
    id_niveau: Optional[UUID] = None


class Group(GroupBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
