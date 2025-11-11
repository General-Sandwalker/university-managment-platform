import uuid
from sqlalchemy import Column, String, Integer, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Room(Base):
    __tablename__ = "salle"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    code = Column(String, unique=True, nullable=False, index=True)  # e.g., "A101", "B205"
    type = Column(String, nullable=False)  # e.g., "lecture_hall", "lab", "office"
    capacite = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    schedules = relationship("Schedule", back_populates="room")
