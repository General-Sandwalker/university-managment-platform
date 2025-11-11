import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Specialty(Base):
    __tablename__ = "specialite"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(String, nullable=False, index=True)
    id_departement = Column(UUID(as_uuid=True), ForeignKey("departement.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    department = relationship("Department", back_populates="specialties")
    levels = relationship("Level", back_populates="specialty", cascade="all, delete-orphan")
    students = relationship("Student", back_populates="specialty")
