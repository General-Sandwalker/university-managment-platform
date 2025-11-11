import uuid
from sqlalchemy import Column, Date, Time, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Schedule(Base):
    __tablename__ = "emploi_temps"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    date = Column(Date, nullable=False, index=True)
    heure_debut = Column(Time, nullable=False)
    heure_fin = Column(Time, nullable=False)
    id_salle = Column(UUID(as_uuid=True), ForeignKey("salle.id"), nullable=False)
    id_matiere = Column(UUID(as_uuid=True), ForeignKey("matiere.id"), nullable=False)
    id_groupe = Column(UUID(as_uuid=True), ForeignKey("groupe.id"), nullable=False)
    id_enseignant = Column(UUID(as_uuid=True), ForeignKey("enseignant.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    room = relationship("Room", back_populates="schedules")
    subject = relationship("Subject", back_populates="schedules")
    group = relationship("Group", back_populates="schedules")
    teacher = relationship("Teacher", back_populates="schedules")
    absences = relationship("Absence", back_populates="schedule")
