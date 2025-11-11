from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class SubjectBase(BaseModel):
    nom: str
    id_niveau: UUID
    id_enseignant: UUID


class SubjectCreate(SubjectBase):
    pass


class SubjectUpdate(BaseModel):
    nom: Optional[str] = None
    id_niveau: Optional[UUID] = None
    id_enseignant: Optional[UUID] = None


class Subject(SubjectBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
