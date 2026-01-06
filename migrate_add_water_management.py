"""
Migration script to add WaterManagement table
Run this script once to update your database schema.
"""
from app import app
from models import db, WaterManagement
from sqlalchemy import inspect

def migrate_database():
    with app.app_context():
        # Create all tables first
        db.create_all()
        
        # Check if water_management table exists
        inspector = db.inspect(db.engine)
        tables = inspector.get_table_names()
        
        if 'water_management' not in tables:
            print("Creating water_management table...")
            db.create_all()
            print("[OK] water_management table created successfully")
        else:
            print("[OK] water_management table already exists")
        
        print("\nMigration completed successfully!")
        print("Water Management feature is now available.")

if __name__ == '__main__':
    migrate_database()

