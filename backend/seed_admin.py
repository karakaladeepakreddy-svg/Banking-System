from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from app.core import security
from app.core.config import settings

def create_admin_user():
    if not settings.ADMIN_PASSWORD:
        print("Set ADMIN_PASSWORD in backend/.env first (see .env.example)")
        return

    # Ensure tables exist
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if admin already exists
        admin_email = settings.ADMIN_EMAIL
        existing_admin = db.query(models.User).filter(models.User.email == admin_email).first()
        
        if existing_admin:
            print(f"Admin user already exists: {admin_email}")
            # Update password to ensure it matches
            existing_admin.password_hash = security.get_password_hash(settings.ADMIN_PASSWORD)
            existing_admin.is_active = 1
            db.commit()
            print("Admin password updated from ADMIN_PASSWORD and user activated")
            return

        # Create Admin User
        admin_user = models.User(
            email=admin_email,
            password_hash=security.get_password_hash(settings.ADMIN_PASSWORD),
            name="System Administrator",
            mobile="9999999999",
            role=models.UserRole.ADMIN.value,
            is_active=1
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        
        print(f"Admin user created successfully!")
        print(f"Email: {admin_email}")

    except Exception as e:
        print(f"Error creating admin user: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    create_admin_user()
