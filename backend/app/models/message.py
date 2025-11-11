import uuid
from sqlalchemy import Column, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from ..database import Base


class Message(Base):
    __tablename__ = "message"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    id_expediteur = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id"), nullable=False)
    id_destinataire = Column(UUID(as_uuid=True), ForeignKey("utilisateur.id"), nullable=False)
    contenu = Column(Text, nullable=False)
    date = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    read = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    sender = relationship("User", foreign_keys=[id_expediteur])
    recipient = relationship("User", foreign_keys=[id_destinataire])
