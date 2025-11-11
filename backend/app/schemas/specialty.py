from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class SpecialtyBase(BaseModel):
    nom: str
    id_departement: UUID


class SpecialtyCreate(SpecialtyBase):
    pass


class SpecialtyUpdate(BaseModel):
    nom: Optional[str] = None
    id_departement: Optional[UUID] = None


class Specialty(SpecialtyBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
