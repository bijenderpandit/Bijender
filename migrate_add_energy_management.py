"""
Migration script to add EnergyManagement table
Run this script once to update your database schema.
"""
from app import app
from models import db, EnergyManagement
from sqlalchemy import inspect

def migrate_database():
    with app.app_context():
        # Create all tables first
        db.create_all()
        
        # Check if energy_management table exists
        inspector = db.inspect(db.engine)
        tables = inspector.get_table_names()
        
        if 'energy_management' not in tables:
            print("Creating energy_management table...")
            db.create_all()
            print("[OK] energy_management table created successfully")
        else:
            print("[OK] energy_management table already exists")
        
        print("\nMigration completed successfully!")
        print("Energy Management feature is now available.")

if __name__ == '__main__':
    migrate_database()

