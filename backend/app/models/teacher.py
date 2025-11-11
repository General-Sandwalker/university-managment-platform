import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Teacher(Base):
    __tablename__ = "enseignant"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    cin = Column(String, unique=True, nullable=False, index=True)
    id_departement = Column(UUID(as_uuid=True), ForeignKey("departement.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    department = relationship("Department", back_populates="teachers")
    subjects = relationship("Subject", back_populates="teacher")
    schedules = relationship("Schedule", back_populates="teacher")
