from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID


class StudentBase(BaseModel):
    nom: str
    prenom: str
    email: EmailStr
    cin: str
    id_groupe: Optional[UUID] = None
    id_specialite: UUID


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None
    email: Optional[EmailStr] = None
    cin: Optional[str] = None
    id_groupe: Optional[UUID] = None
    id_specialite: Optional[UUID] = None


class Student(StudentBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
