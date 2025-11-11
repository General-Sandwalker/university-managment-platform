from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from datetime import date
from ..database import get_db
from ..models.schedule import Schedule
from ..schemas.schedule import Schedule as ScheduleSchema, ScheduleCreate, ScheduleUpdate, ScheduleValidation
from ..dependencies import get_current_admin_user, get_current_user
from ..models.user import User
from ..services.schedule_service import validate_schedule_conflicts

router = APIRouter()

@router.get("", response_model=dict)
async def list_schedules(
    skip: int = 0, limit: int = 100, start_date: date = None, end_date: date = None,
    group_id: UUID = None, teacher_id: UUID = None, room_id: UUID = None,
    current_user: User = Depends(get_current_user), db: Session = Depends(get_db)
):
    query = db.query(Schedule)
    if start_date:
        query = query.filter(Schedule.date >= start_date)
    if end_date:
        query = query.filter(Schedule.date <= end_date)
    if group_id:
        query = query.filter(Schedule.id_groupe == group_id)
    if teacher_id:
        query = query.filter(Schedule.id_enseignant == teacher_id)
    if room_id:
        query = query.filter(Schedule.id_salle == room_id)
    
    total = query.count()
    schedules = query.offset(skip).limit(limit).all()
    return {"total": total, "schedules": schedules}

@router.get("/{schedule_id}", response_model=ScheduleSchema)
async def get_schedule(schedule_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    obj = db.query(Schedule).filter(Schedule.id == schedule_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Schedule not found")
    return obj

@router.post("", response_model=ScheduleSchema, status_code=status.HTTP_201_CREATED)
async def create_schedule(data: ScheduleCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    conflicts = validate_schedule_conflicts(db, data)
    if conflicts:
        raise HTTPException(status_code=409, detail=f"Schedule conflicts detected: {conflicts}")
    
    obj = Schedule(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.put("/{schedule_id}", response_model=ScheduleSchema)
async def update_schedule(schedule_id: UUID, data: ScheduleUpdate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Schedule).filter(Schedule.id == schedule_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Schedule not found")
    
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    
    conflicts = validate_schedule_conflicts(db, obj, exclude_id=schedule_id)
    if conflicts:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Schedule conflicts detected: {conflicts}")
    
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{schedule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_schedule(schedule_id: UUID, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    obj = db.query(Schedule).filter(Schedule.id == schedule_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Schedule not found")
    db.delete(obj)
    db.commit()
    return None

@router.post("/validate", response_model=ScheduleValidation)
async def validate_schedule(data: ScheduleCreate, current_user: User = Depends(get_current_admin_user), db: Session = Depends(get_db)):
    conflicts = validate_schedule_conflicts(db, data)
    return {"valid": len(conflicts) == 0, "conflicts": conflicts}
