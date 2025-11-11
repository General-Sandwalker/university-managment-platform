from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class AbsenceBase(BaseModel):
    id_etudiant: UUID
    id_emploi: UUID
    motif: Optional[str] = None
    statut: str = "unjustified"


class AbsenceCreate(AbsenceBase):
    pass


class AbsenceBulkCreate(BaseModel):
    id_emploi: UUID
    student_ids: List[UUID]


class AbsenceUpdate(BaseModel):
    motif: Optional[str] = None
    statut: Optional[str] = None


class Absence(AbsenceBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
