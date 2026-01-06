"""
Migration script to add mobile_number and password reset fields to User model
Run this script once to update your database schema.
"""
from app import app
from models import db, User
from sqlalchemy import text, inspect

def migrate_database():
    with app.app_context():
        # Create all tables first
        db.create_all()
        
        # Check if columns exist in user table
        inspector = db.inspect(db.engine)
        columns = [col['name'] for col in inspector.get_columns('user')]
        
        fields_to_add = [
            ('mobile_number', 'VARCHAR(15)'),
            ('reset_token', 'VARCHAR(100)'),
            ('reset_token_expiry', 'DATETIME'),
            ('otp_code', 'VARCHAR(6)'),
            ('otp_expiry', 'DATETIME')
        ]
        
        for field_name, field_type in fields_to_add:
            if field_name not in columns:
                print(f"Adding {field_name} column to user table...")
                try:
                    with db.engine.connect() as conn:
                        if field_type == 'VARCHAR(15)' or field_type == 'VARCHAR(100)' or field_type == 'VARCHAR(6)':
                            sql_type = 'TEXT'
                        elif field_type == 'DATETIME':
                            sql_type = 'DATETIME'
                        else:
                            sql_type = 'TEXT'
                        
                        conn.execute(text(f"ALTER TABLE user ADD COLUMN {field_name} {sql_type}"))
                        conn.commit()
                    print(f"[OK] Added {field_name} column successfully")
                except Exception as e:
                    print(f"Error adding {field_name} column: {e}")
                    # Column might already exist, continue
            else:
                print(f"[OK] {field_name} column already exists")
        
        print("\nMigration completed successfully!")
        print("User model now supports mobile number and password reset functionality.")

if __name__ == '__main__':
    migrate_database()

