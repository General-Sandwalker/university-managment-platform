import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Level(Base):
    __tablename__ = "niveau"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    nom = Column(String, nullable=False, index=True)  # e.g., "L1", "L2", "L3", "M1", "M2"
    id_specialite = Column(UUID(as_uuid=True), ForeignKey("specialite.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    specialty = relationship("Specialty", back_populates="levels")
    groups = relationship("Group", back_populates="level", cascade="all, delete-orphan")
    subjects = relationship("Subject", back_populates="level")
