import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from ..database import Base


class AbsenceStatus(str, enum.Enum):
    justified = "justified"
    unjustified = "unjustified"
    pending = "pending"


class Absence(Base):
    __tablename__ = "absence"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    id_etudiant = Column(UUID(as_uuid=True), ForeignKey("etudiant.id"), nullable=False)
    id_emploi = Column(UUID(as_uuid=True), ForeignKey("emploi_temps.id"), nullable=False)
    motif = Column(String, nullable=True)
    statut = Column(Enum(AbsenceStatus), nullable=False, default=AbsenceStatus.unjustified)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    student = relationship("Student", back_populates="absences")
    schedule = relationship("Schedule", back_populates="absences")
