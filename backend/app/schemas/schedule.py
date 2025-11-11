from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date, time
from uuid import UUID


class ScheduleBase(BaseModel):
    date: date
    heure_debut: time
    heure_fin: time
    id_salle: UUID
    id_matiere: UUID
    id_groupe: UUID
    id_enseignant: UUID


class ScheduleCreate(ScheduleBase):
    pass


class ScheduleUpdate(BaseModel):
    date: Optional[date] = None
    heure_debut: Optional[time] = None
    heure_fin: Optional[time] = None
    id_salle: Optional[UUID] = None
    id_matiere: Optional[UUID] = None
    id_groupe: Optional[UUID] = None
    id_enseignant: Optional[UUID] = None


class Schedule(ScheduleBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class ScheduleValidation(BaseModel):
    valid: bool
    conflicts: list = []
