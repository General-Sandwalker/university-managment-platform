from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class DepartmentBase(BaseModel):
    nom: str


class DepartmentCreate(DepartmentBase):
    pass


class DepartmentUpdate(BaseModel):
    nom: Optional[str] = None


class Department(DepartmentBase):
    id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class DepartmentWithSpecialties(Department):
    specialties: List["Specialty"] = []
    
    class Config:
        from_attributes = True


# Forward reference will be resolved after Specialty schema is imported
from .specialty import Specialty
DepartmentWithSpecialties.model_rebuild()
