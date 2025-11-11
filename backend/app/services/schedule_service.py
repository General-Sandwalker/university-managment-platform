from sqlalchemy.orm import Session
from datetime import time
from uuid import UUID
from ..models.schedule import Schedule


def validate_schedule_conflicts(db: Session, schedule_data, exclude_id: UUID = None):
    """
    Validate schedule for conflicts (room, teacher, group availability)
    Returns list of conflict descriptions
    """
    conflicts = []
    
    # Extract schedule data
    if hasattr(schedule_data, 'model_dump'):
        data = schedule_data.model_dump()
    else:
        data = {
            'date': schedule_data.date,
            'heure_debut': schedule_data.heure_debut,
            'heure_fin': schedule_data.heure_fin,
            'id_salle': schedule_data.id_salle,
            'id_matiere': schedule_data.id_matiere,
            'id_groupe': schedule_data.id_groupe,
            'id_enseignant': schedule_data.id_enseignant,
        }
    
    # Validate time logic
    if data['heure_fin'] <= data['heure_debut']:
        conflicts.append("End time must be after start time")
        return conflicts
    
    # Check for room conflicts
    room_query = db.query(Schedule).filter(
        Schedule.date == data['date'],
        Schedule.id_salle == data['id_salle'],
        Schedule.heure_debut < data['heure_fin'],
        Schedule.heure_fin > data['heure_debut']
    )
    if exclude_id:
        room_query = room_query.filter(Schedule.id != exclude_id)
    
    if room_query.first():
        conflicts.append(f"Room is already booked for this time slot")
    
    # Check for teacher conflicts
    teacher_query = db.query(Schedule).filter(
        Schedule.date == data['date'],
        Schedule.id_enseignant == data['id_enseignant'],
        Schedule.heure_debut < data['heure_fin'],
        Schedule.heure_fin > data['heure_debut']
    )
    if exclude_id:
        teacher_query = teacher_query.filter(Schedule.id != exclude_id)
    
    if teacher_query.first():
        conflicts.append(f"Teacher is already scheduled for another class at this time")
    
    # Check for group conflicts
    group_query = db.query(Schedule).filter(
        Schedule.date == data['date'],
        Schedule.id_groupe == data['id_groupe'],
        Schedule.heure_debut < data['heure_fin'],
        Schedule.heure_fin > data['heure_debut']
    )
    if exclude_id:
        group_query = group_query.filter(Schedule.id != exclude_id)
    
    if group_query.first():
        conflicts.append(f"Group is already scheduled for another class at this time")
    
    return conflicts
