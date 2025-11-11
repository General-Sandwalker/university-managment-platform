import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Subject(Base):
    __tablename__ = "matiere"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(String, nullable=False, index=True)
    id_niveau = Column(UUID(as_uuid=True), ForeignKey("niveau.id"), nullable=False)
    id_enseignant = Column(UUID(as_uuid=True), ForeignKey("enseignant.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    level = relationship("Level", back_populates="subjects")
    teacher = relationship("Teacher", back_populates="subjects")
    schedules = relationship("Schedule", back_populates="subject")
