from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


class MessageBase(BaseModel):
    id_destinataire: UUID
    contenu: str


class MessageCreate(MessageBase):
    pass


class Message(BaseModel):
    id: UUID
    id_expediteur: UUID
    id_destinataire: UUID
    contenu: str
    date: datetime
    read: bool
    created_at: datetime
    
    class Config:
        from_attributes = True
