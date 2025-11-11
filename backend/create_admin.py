"""
Create initial admin user for the University Management Platform
Run this script after setting up the database and running migrations
"""

import sys
import os

# Add the app directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal
from app.models.user import User
from app.utils.security import get_password_hash
import uuid


def create_admin():
    """Create initial admin user"""
    db = SessionLocal()
    
    try:
        # Check if admin already exists
        existing_admin = db.query(User).filter(User.login == "admin").first()
        if existing_admin:
            print("❌ Admin user already exists!")
            print(f"   Email: {existing_admin.email}")
            print(f"   Login: {existing_admin.login}")
            return
        
        # Create admin user
        admin = User(
            id=uuid.uuid4(),
            nom="Admin",
            prenom="System",
            email="admin@university.edu",
            role="admin",
            login="admin",
            mdp_hash=get_password_hash("Admin123!")
        )
        
        db.add(admin)
        db.commit()
        
        print("✅ Admin user created successfully!")
        print("")
        print("📧 Login credentials:")
        print(f"   Email: {admin.email}")
        print(f"   Login: {admin.login}")
        print(f"   Password: Admin123!")
        print("")
        print("⚠️  Please change the password after first login!")
        print("   Use: POST /api/auth/change-password")
        
    except Exception as e:
        print(f"❌ Error creating admin user: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("=" * 50)
    print("University Management Platform")
    print("Create Initial Admin User")
    print("=" * 50)
    print("")
    
    create_admin()
    
    print("")
    print("=" * 50)
