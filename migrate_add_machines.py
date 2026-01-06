"""
Migration script to add Machine model and machine_id to InventoryTransaction
Run this script once to update your database schema.
"""
from app import app
from models import db, Machine, InventoryTransaction
from sqlalchemy import text

def migrate_database():
    with app.app_context():
        # Create machine table if it doesn't exist
        db.create_all()
        
        # Check if machine_id column exists in inventory_transaction
        inspector = db.inspect(db.engine)
        columns = [col['name'] for col in inspector.get_columns('inventory_transaction')]
        
        if 'machine_id' not in columns:
            print("Adding machine_id column to inventory_transaction table...")
            try:
                # SQLite doesn't support ALTER TABLE ADD COLUMN with foreign key directly
                # So we'll add the column first, then we can add the foreign key constraint
                with db.engine.connect() as conn:
                    conn.execute(text("ALTER TABLE inventory_transaction ADD COLUMN machine_id INTEGER"))
                    conn.commit()
                print("[OK] Added machine_id column successfully")
            except Exception as e:
                print(f"Error adding column: {e}")
                # Column might already exist, continue
        else:
            print("[OK] machine_id column already exists")
        
        # Check if machine table exists and has data
        machine_count = Machine.query.count()
        
        if machine_count == 0:
            print("Populating machine table...")
            machine_list = [
                'VMC -2', 'VMC -3', 'VMC -4', 'VMC -5', 'VMC -6', 'VMC-7', 'VMC -8', 'VMC-9',
                'CNC-1', 'CNC-2', 'CNC-3', 'CNC-4', 'CNC-5', 'CNC-6', 'CNC-7', 'CNC-8', 'CNC -9',
                'Laser Cutting Machine -1', 'Laser Cutting Machine -2',
                'Bending Machine -1', 'Bending Machine -2', 'Bending Machine -3', 'Bending Machine -4', 'Bending Machine -5',
                'Tube Laser',
                'Donladson exhaust unit',
                'EOT Crane -1', 'EOT Crane -2', 'EOT Crane -3', 'EOT Crane -4', 'EOT Crane -5',
                'EOT Crane -6', 'EOT Crane -7', 'EOT Crane -8', 'EOT Crane -9',
                'Pallet Stacker',
                'Modular Aluminium Crane',
                'Shot Blasting',
                'Oven + PT Line',
                'Powder coating',
                'ASRS -1', 'ASRS -2',
                'Pallet lift',
                'MLS',
                'Forklift -1', 'Forklift -2', 'Forklift -3',
                'Bandsaw Machine -1', 'Band saw Machine-2',
                'Milling Machine',
                'Surface Grinding machine',
                'Tapping Machine-1', 'Tapping Machine-2', 'Tapping Machine-3', 'Tapping Machine-4',
                'Welding machine -1', 'Welding machine -2', 'Welding machine -3', 'Welding machine -4',
                'SPM welding',
                'Laser Marking',
                'Air Dryer',
                'Solar Panel',
                'Nitrogen tank',
                'Weight Machine',
                'Air Compressor -1', 'Air Compressor -2', 'Air Compressor -3', 'Air Compressor -4',
                'DG Set -1', 'DG Set -2', 'DG Set -3',
                'Transformer-1', 'Transformer-2',
                'VCB-1', 'VCB-2', 'VCB-3', 'VCB-4',
                'LT Panel',
                'APFC Panel',
                'RTCC',
                'UPS-01', 'UPS-02', 'UPS-03', 'UPS-04', 'UPS-05', 'UPS-06',
                'STP',
                'ETP',
                'WTP',
                'RO',
                'ACB (Spare)',
                'ACB (HPFC 0107-SS)',
                'ACB (UPS-0109-SS)',
                'ACB (DG Incomer-1)',
                'ACB (Transformer-2)',
                'ACB ( Bus Coupler)',
                'ACB (Transformer-1)',
                'ACB (DG Incomer-1)',
                'ACB (MFEP-105.SS)',
                'ACB (HPFC 0106-SS)',
                'ACB ( UPS-0108-SS)',
                'ACB (UPS Incomer)',
                'ACB ( HPFC Incomer)',
                'ACB( Main incomer)',
                'ACB( To MLTP Sec-1)',
                'ACB (DG-1 Incomer)',
                'ACB (DG-2 Incomer)',
                'ACB (DG-3 Incomer)',
                'ACB( To MLTP Sec-2)',
                'Manual Lathe',
                'Milling Machine',
                'D.G Set-1', 'D.G set-2',
                'Air Compressor-1', 'Air Compressor-2', 'Air Compressor-3',
                'UPS-1', 'UPS-2', 'UPS-3',
                'STP',
                'Transfomer',
                'RTCC',
                'VCB',
                'Lift-1', 'Lift-2',
                'EOT Crane-1', 'EOT Crane- 2', 'EOT Crane -3',
                'Linde Forklift',
                'Robotic Welding',
                'Maini Forklift',
                'ASRS',
                'MINI Load',
                'ACB (Transformer-1)',
                'ACB (Grid)',
                'ACB ( Bus Coupler)',
                'ACB (DG Incomer-1))',
                'ACB (DG Incomer-2)',
                'ACB (Capacitor Bank)',
                'ACB (Shop Floor)',
                'Solar Panel'
            ]
            
            # Remove duplicates while preserving order
            seen = set()
            unique_machines = []
            for machine in machine_list:
                if machine not in seen:
                    seen.add(machine)
                    unique_machines.append(machine)
            
            for machine_name in unique_machines:
                # Check if machine already exists
                existing = Machine.query.filter_by(name=machine_name).first()
                if not existing:
                    machine = Machine(name=machine_name)
                    db.session.add(machine)
            
            db.session.commit()
            print(f"[OK] Added {len(unique_machines)} machines to database")
        else:
            print(f"[OK] Machine table already has {machine_count} machines")
        
        print("\nMigration completed successfully!")
        print("You can now use machine selection in transactions.")

if __name__ == '__main__':
    migrate_database()

