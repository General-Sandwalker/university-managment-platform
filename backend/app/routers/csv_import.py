from fastapi import APIRouter, Depends, HTTPException, File, UploadFile, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from uuid import UUID
from io import StringIO, BytesIO
import csv
from ..database import get_db
from ..dependencies import get_current_admin_user
from ..models.user import User
from ..services.csv_service import import_students_csv, import_teachers_csv, export_students_csv, export_teachers_csv

router = APIRouter()

@router.post("/import/students")
async def import_students(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Import students from CSV file"""
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV")
    
    content = await file.read()
    csv_data = content.decode('utf-8')
    
    result = import_students_csv(db, csv_data)
    return result

@router.post("/import/teachers")
async def import_teachers(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Import teachers from CSV file"""
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV")
    
    content = await file.read()
    csv_data = content.decode('utf-8')
    
    result = import_teachers_csv(db, csv_data)
    return result

@router.get("/export/students")
async def export_students(
    group_id: UUID = None,
    specialty_id: UUID = None,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Export students to CSV file"""
    csv_content = export_students_csv(db, group_id, specialty_id)
    
    output = BytesIO()
    output.write(csv_content.encode('utf-8'))
    output.seek(0)
    
    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=students.csv"}
    )

@router.get("/export/teachers")
async def export_teachers(
    department_id: UUID = None,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Export teachers to CSV file"""
    csv_content = export_teachers_csv(db, department_id)
    
    output = BytesIO()
    output.write(csv_content.encode('utf-8'))
    output.seek(0)
    
    return StreamingResponse(
        output,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=teachers.csv"}
    )
