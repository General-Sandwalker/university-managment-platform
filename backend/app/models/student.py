import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Student(Base):
    __tablename__ = "etudiant"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    cin = Column(String, unique=True, nullable=False, index=True)
    id_groupe = Column(UUID(as_uuid=True), ForeignKey("groupe.id"), nullable=True)
    id_specialite = Column(UUID(as_uuid=True), ForeignKey("specialite.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    group = relationship("Group", back_populates="students")
    specialty = relationship("Specialty", back_populates="students")
    absences = relationship("Absence", back_populates="student")
