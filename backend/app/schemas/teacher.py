from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID


class TeacherBase(BaseModel):
    nom: str
    prenom: str
    email: EmailStr
    cin: str
    id_departement: UUID


class TeacherCreate(TeacherBase):
    pass


class TeacherUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None
    email: Optional[EmailStr] = None
    cin: Optional[str] = None
    id_departement: Optional[UUID] = None


class Teacher(TeacherBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
