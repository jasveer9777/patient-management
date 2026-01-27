import json
import sys
from passlib.context import CryptContext
from database import SessionLocal, init_db, PatientDB, UserDB

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def migrate_patients():
    """Migrate patient data from JSON file to database"""
    print("Starting patient data migration...")
    
    # Initialize database (create tables)
    init_db()
    
    # Load existing patient data from JSON
    try:
        with open('data/patients.json', 'r') as f:
            patients_data = json.load(f)
    except FileNotFoundError:
        print("No patients.json file found. Skipping patient migration.")
        patients_data = {}
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Add patients to database
        for patient_id, patient_info in patients_data.items():
            # Check if patient already exists
            existing_patient = db.query(PatientDB).filter(PatientDB.id == patient_id).first()
            if not existing_patient:
                patient = PatientDB(
                    id=patient_id,
                    name=patient_info['name'],
                    city=patient_info['city'],
                    age=patient_info['age'],
                    gender=patient_info['gender'],
                    height=patient_info['height'],
                    weight=patient_info['weight']
                )
                db.add(patient)
                print(f"Added patient: {patient_id} - {patient_info['name']}")
            else:
                print(f"Patient {patient_id} already exists, skipping.")
        
        db.commit()
        print(f"✅ Successfully migrated {len(patients_data)} patients to database!")
    except Exception as e:
        db.rollback()
        print(f"❌ Error migrating patients: {e}")
        raise
    finally:
        db.close()


def seed_users():
    """Add initial users to the database"""
    print("\nSeeding users...")
    
    # Default users
    default_users = {
        "admin": "admin123",
        "doctor": "docpass",
        "jsp": "jsp"
    }
    
    db = SessionLocal()
    
    try:
        for username, password in default_users.items():
            # Check if user already exists
            existing_user = db.query(UserDB).filter(UserDB.username == username).first()
            if not existing_user:
                hashed_password = pwd_context.hash(password)
                user = UserDB(username=username, password=hashed_password)
                db.add(user)
                print(f"Added user: {username}")
            else:
                print(f"User {username} already exists, skipping.")
        
        db.commit()
        print(f"✅ Successfully seeded {len(default_users)} users!")
    except Exception as e:
        db.rollback()
        print(f"❌ Error seeding users: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    print("=" * 50)
    print("DATABASE MIGRATION SCRIPT")
    print("=" * 50)
    
    try:
        migrate_patients()
        seed_users()
        print("\n" + "=" * 50)
        print("✅ MIGRATION COMPLETED SUCCESSFULLY!")
        print("=" * 50)
    except Exception as e:
        print("\n" + "=" * 50)
        print(f"❌ MIGRATION FAILED: {e}")
        print("=" * 50)
        sys.exit(1)
