from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class LevelBase(BaseModel):
    nom: str
    id_specialite: UUID


class LevelCreate(LevelBase):
    pass


class LevelUpdate(BaseModel):
    nom: Optional[str] = None
    id_specialite: Optional[UUID] = None


class Level(LevelBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
