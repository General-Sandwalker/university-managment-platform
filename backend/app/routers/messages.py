from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.message import Message
from ..schemas.message import Message as MessageSchema, MessageCreate
from ..dependencies import get_current_user
from ..models.user import User
from sqlalchemy import or_

router = APIRouter()

@router.get("", response_model=dict)
async def list_messages(
    skip: int = 0, limit: int = 50, type_filter: str = "received", read: bool = None,
    current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    if type_filter == "received":
        query = db.query(Message).filter(Message.id_destinataire == current_user.id)
    elif type_filter == "sent":
        query = db.query(Message).filter(Message.id_expediteur == current_user.id)
    else:
        query = db.query(Message).filter(
            or_(Message.id_expediteur == current_user.id, Message.id_destinataire == current_user.id)
        )
    
    if read is not None:
        query = query.filter(Message.read == read)
    
    query = query.order_by(Message.date.desc())
    total = query.count()
    messages = query.offset(skip).limit(limit).all()
    return {"total": total, "messages": messages}

@router.get("/conversations/{user_id}", response_model=list[MessageSchema])
async def get_conversation(
    user_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    messages = db.query(Message).filter(
        or_(
            (Message.id_expediteur == current_user.id) & (Message.id_destinataire == user_id),
            (Message.id_expediteur == user_id) & (Message.id_destinataire == current_user.id)
        )
    ).order_by(Message.date.asc()).all()
    return messages

@router.get("/{message_id}", response_model=MessageSchema)
async def get_message(message_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Message).filter(Message.id == message_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Message not found")
    
    if obj.id_destinataire != current_user.id and obj.id_expediteur != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this message")
    
    if obj.id_destinataire == current_user.id and not obj.read:
        obj.read = True
        db.commit()
    
    return obj

@router.post("", response_model=MessageSchema, status_code=status.HTTP_201_CREATED)
async def create_message(data: MessageCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if data.id_destinataire == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot send message to yourself")
    
    obj = Message(
        id_expediteur=current_user.id,
        id_destinataire=data.id_destinataire,
        contenu=data.contenu
    )
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_message(message_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Message).filter(Message.id == message_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Message not found")
    
    if obj.id_expediteur != current_user.id and obj.id_destinataire != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this message")
    
    db.delete(obj)
    db.commit()
    return None
