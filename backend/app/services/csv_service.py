from sqlalchemy.orm import Session
from uuid import UUID
import csv
from io import StringIO
from ..models.student import Student
from ..models.teacher import Teacher
from ..models.user import User
from ..utils.security import get_password_hash


def import_students_csv(db: Session, csv_data: str):
    """
    Import students from CSV data
    CSV Format: cin,nom,prenom,email,id_groupe,id_specialite
    """
    imported = 0
    errors = []
    
    csv_file = StringIO(csv_data)
    reader = csv.DictReader(csv_file)
    
    for row_num, row in enumerate(reader, start=2):
        try:
            # Check if student already exists
            existing = db.query(Student).filter(
                (Student.cin == row['cin']) | (Student.email == row['email'])
            ).first()
            
            if existing:
                errors.append(f"Row {row_num}: Student with CIN {row['cin']} or email {row['email']} already exists")
                continue
            
            # Create student
            student = Student(
                cin=row['cin'],
                nom=row['nom'],
                prenom=row['prenom'],
                email=row['email'],
                id_groupe=UUID(row['id_groupe']) if row.get('id_groupe') else None,
                id_specialite=UUID(row['id_specialite'])
            )
            db.add(student)
            
            # Create user account
            login = row['email'].split('@')[0]
            temp_password = f"{row['cin']}Temp123!"
            
            user = User(
                nom=row['nom'],
                prenom=row['prenom'],
                email=row['email'],
                role="student",
                login=login,
                mdp_hash=get_password_hash(temp_password)
            )
            db.add(user)
            
            imported += 1
            
        except Exception as e:
            errors.append(f"Row {row_num}: {str(e)}")
            continue
    
    if errors:
        db.rollback()
        return {"imported": 0, "errors": errors}
    
    db.commit()
    return {"imported": imported, "errors": []}


def import_teachers_csv(db: Session, csv_data: str):
    """
    Import teachers from CSV data
    CSV Format: cin,nom,prenom,email,id_departement
    """
    imported = 0
    errors = []
    
    csv_file = StringIO(csv_data)
    reader = csv.DictReader(csv_file)
    
    for row_num, row in enumerate(reader, start=2):
        try:
            # Check if teacher already exists
            existing = db.query(Teacher).filter(
                (Teacher.cin == row['cin']) | (Teacher.email == row['email'])
            ).first()
            
            if existing:
                errors.append(f"Row {row_num}: Teacher with CIN {row['cin']} or email {row['email']} already exists")
                continue
            
            # Create teacher
            teacher = Teacher(
                cin=row['cin'],
                nom=row['nom'],
                prenom=row['prenom'],
                email=row['email'],
                id_departement=UUID(row['id_departement'])
            )
            db.add(teacher)
            
            # Create user account
            login = row['email'].split('@')[0]
            temp_password = f"{row['cin']}Temp123!"
            
            user = User(
                nom=row['nom'],
                prenom=row['prenom'],
                email=row['email'],
                role="teacher",
                login=login,
                mdp_hash=get_password_hash(temp_password)
            )
            db.add(user)
            
            imported += 1
            
        except Exception as e:
            errors.append(f"Row {row_num}: {str(e)}")
            continue
    
    if errors:
        db.rollback()
        return {"imported": 0, "errors": errors}
    
    db.commit()
    return {"imported": imported, "errors": []}


def export_students_csv(db: Session, group_id: UUID = None, specialty_id: UUID = None):
    """
    Export students to CSV format
    """
    query = db.query(Student)
    
    if group_id:
        query = query.filter(Student.id_groupe == group_id)
    if specialty_id:
        query = query.filter(Student.id_specialite == specialty_id)
    
    students = query.all()
    
    output = StringIO()
    writer = csv.writer(output)
    
    # Write header
    writer.writerow(['cin', 'nom', 'prenom', 'email', 'id_groupe', 'id_specialite'])
    
    # Write data
    for student in students:
        writer.writerow([
            student.cin,
            student.nom,
            student.prenom,
            student.email,
            str(student.id_groupe) if student.id_groupe else '',
            str(student.id_specialite)
        ])
    
    return output.getvalue()


def export_teachers_csv(db: Session, department_id: UUID = None):
    """
    Export teachers to CSV format
    """
    query = db.query(Teacher)
    
    if department_id:
        query = query.filter(Teacher.id_departement == department_id)
    
    teachers = query.all()
    
    output = StringIO()
    writer = csv.writer(output)
    
    # Write header
    writer.writerow(['cin', 'nom', 'prenom', 'email', 'id_departement'])
    
    # Write data
    for teacher in teachers:
        writer.writerow([
            teacher.cin,
            teacher.nom,
            teacher.prenom,
            teacher.email,
            str(teacher.id_departement)
        ])
    
    return output.getvalue()
