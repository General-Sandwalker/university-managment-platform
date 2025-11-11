from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from ..database import get_db
from ..models.absence import Absence
from ..schemas.absence import Absence as AbsenceSchema, AbsenceCreate, AbsenceUpdate, AbsenceBulkCreate
from ..dependencies import get_current_admin_user, get_current_teacher_user, get_current_user
from ..models.user import User

router = APIRouter()

@router.get("", response_model=dict)
async def list_absences(
    skip: int = 0, limit: int = 100, student_id: UUID = None, schedule_id: UUID = None, 
    status_filter: str = None, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    query = db.query(Absence)
    if student_id:
        query = query.filter(Absence.id_etudiant == student_id)
    if schedule_id:
        query = query.filter(Absence.id_emploi == schedule_id)
    if status_filter:
        query = query.filter(Absence.statut == status_filter)
    
    total = query.count()
    absences = query.offset(skip).limit(limit).all()
    return {"total": total, "absences": absences}

@router.get("/{absence_id}", response_model=AbsenceSchema)
async def get_absence(absence_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Absence).filter(Absence.id == absence_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Absence not found")
    return obj

@router.post("", response_model=AbsenceSchema, status_code=status.HTTP_201_CREATED)
async def create_absence(data: AbsenceCreate, current_user: User = Depends(get_current_teacher_user), db: Session = Depends(get_db)):
    obj = Absence(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.post("/bulk", response_model=dict)
async def create_bulk_absences(data: AbsenceBulkCreate, current_user: User = Depends(get_current_teacher_user), db: Session = Depends(get_db)):
    absences = []
    for student_id in data.student_ids:
        absence = Absence(
            id_etudiant=student_id,
            id_emploi=data.id_emploi,
            statut="unjustified"
        )
        db.add(absence)
        absences.append(absence)
    
    db.commit()
    return {"created": len(absences), "absences": absences}

@router.put("/{absence_id}", response_model=AbsenceSchema)
async def update_absence(absence_id: UUID, data: AbsenceUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Absence).filter(Absence.id == absence_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Absence not found")
    
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{absence_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_absence(absence_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Absence).filter(Absence.id == absence_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Absence not found")
    db.delete(obj)
    db.commit()
    return None
