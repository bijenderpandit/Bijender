from app import app
from models import db, User, Rack, SparePart, InventoryTransaction, Machine
from werkzeug.security import generate_password_hash
from datetime import datetime

def init_database():
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Create admin user
        admin_user = User(
            username='admin',
            email='admin@inventory.com',
            role='admin'
        )
        admin_user.set_password('admin123')
        db.session.add(admin_user)
        
        # Create 25 racks with different types
        rack_types = [
            ('R001', 'Electrical Components', 'Section A', 50),
            ('R002', 'Mechanical Parts', 'Section A', 75),
            ('R003', 'Hydraulic Systems', 'Section B', 60),
            ('R004', 'Pneumatic Components', 'Section B', 40),
            ('R005', 'Electronic Sensors', 'Section C', 80),
            ('R006', 'Control Systems', 'Section C', 45),
            ('R007', 'Motors & Drives', 'Section D', 30),
            ('R008', 'Bearings & Bushings', 'Section D', 100),
            ('R009', 'Fasteners & Hardware', 'Section E', 150),
            ('R010', 'Seals & Gaskets', 'Section E', 90),
            ('R011', 'Filters & Lubricants', 'Section F', 70),
            ('R012', 'Pumps & Valves', 'Section F', 35),
            ('R013', 'Belts & Chains', 'Section G', 55),
            ('R014', 'Gears & Sprockets', 'Section G', 40),
            ('R015', 'Springs & Shocks', 'Section H', 65),
            ('R016', 'Cables & Connectors', 'Section H', 85),
            ('R017', 'Switches & Relays', 'Section I', 95),
            ('R018', 'Circuit Boards', 'Section I', 25),
            ('R019', 'Display Units', 'Section J', 20),
            ('R020', 'Power Supplies', 'Section J', 30),
            ('R021', 'Safety Equipment', 'Section K', 45),
            ('R022', 'Tools & Instruments', 'Section K', 60),
            ('R023', 'Plumbing Fittings', 'Section L', 80),
            ('R024', 'HVAC Components', 'Section L', 50),
            ('R025', 'General Spares', 'Section M', 120)
        ]
        
        racks = []
        for rack_number, rack_name, location, capacity in rack_types:
            rack = Rack(
                rack_number=rack_number,
                rack_name=rack_name,
                location=location,
                capacity=capacity,
                description=f'Storage for {rack_name.lower()}'
            )
            racks.append(rack)
            db.session.add(rack)
        
        db.session.commit()
        
        # Create machines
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
            machine = Machine(name=machine_name)
            db.session.add(machine)
        
        db.session.commit()
        
        # Create sample spare parts
        sample_parts = [
            # Electrical Components (R001)
            ('EL001', 'Circuit Breaker 20A', 'Electrical', 'Schneider', 'ElectroSupply', 45.00, 5, 20, 1),
            ('EL002', 'Fuse 10A', 'Electrical', 'Bussmann', 'ElectroSupply', 2.50, 10, 50, 1),
            ('EL003', 'Relay 24V', 'Electrical', 'Omron', 'ElectroSupply', 15.00, 8, 30, 1),
            
            # Mechanical Parts (R002)
            ('ME001', 'Steel Bearing 6205', 'Mechanical', 'SKF', 'MechParts', 25.00, 15, 40, 2),
            ('ME002', 'Aluminum Shaft 20mm', 'Mechanical', 'Precision', 'MechParts', 35.00, 5, 15, 2),
            ('ME003', 'Coupling Flexible', 'Mechanical', 'Lovejoy', 'MechParts', 120.00, 3, 10, 2),
            
            # Hydraulic Systems (R003)
            ('HY001', 'Hydraulic Pump 5HP', 'Hydraulic', 'Parker', 'HydraTech', 850.00, 2, 5, 3),
            ('HY002', 'Hydraulic Hose 1/2"', 'Hydraulic', 'Gates', 'HydraTech', 45.00, 10, 25, 3),
            ('HY003', 'Hydraulic Cylinder', 'Hydraulic', 'Enerpac', 'HydraTech', 320.00, 3, 8, 3),
            
            # Pneumatic Components (R004)
            ('PN001', 'Air Compressor 2HP', 'Pneumatic', 'Ingersoll', 'PneumaticPro', 450.00, 2, 6, 4),
            ('PN002', 'Pneumatic Valve 3/8"', 'Pneumatic', 'SMC', 'PneumaticPro', 85.00, 8, 20, 4),
            ('PN003', 'Air Filter Element', 'Pneumatic', 'Donaldson', 'PneumaticPro', 12.00, 15, 35, 4),
            
            # Electronic Sensors (R005)
            ('SN001', 'Temperature Sensor PT100', 'Sensors', 'Honeywell', 'SensorTech', 65.00, 10, 25, 5),
            ('SN002', 'Pressure Sensor 0-100PSI', 'Sensors', 'Omega', 'SensorTech', 95.00, 6, 15, 5),
            ('SN003', 'Proximity Sensor Inductive', 'Sensors', 'Pepperl+Fuchs', 'SensorTech', 45.00, 12, 30, 5),
            
            # Control Systems (R006)
            ('CS001', 'PLC Module Digital', 'Control', 'Allen-Bradley', 'ControlSys', 280.00, 4, 10, 6),
            ('CS002', 'HMI Touch Screen 7"', 'Control', 'Siemens', 'ControlSys', 450.00, 2, 6, 6),
            ('CS003', 'VFD Drive 5HP', 'Control', 'ABB', 'ControlSys', 650.00, 3, 8, 6),
            
            # Motors & Drives (R007)
            ('MO001', 'AC Motor 3HP 1800RPM', 'Motors', 'Baldor', 'MotorDrive', 420.00, 3, 8, 7),
            ('MO002', 'DC Motor 1HP', 'Motors', 'Leeson', 'MotorDrive', 280.00, 4, 10, 7),
            ('MO003', 'Servo Motor 750W', 'Motors', 'Yaskawa', 'MotorDrive', 850.00, 2, 5, 7),
            
            # Bearings & Bushings (R008)
            ('BE001', 'Ball Bearing 6206', 'Bearings', 'Timken', 'BearingCo', 18.00, 20, 50, 8),
            ('BE002', 'Tapered Bearing 30206', 'Bearings', 'NSK', 'BearingCo', 35.00, 12, 30, 8),
            ('BE003', 'Bronze Bushing 1"', 'Bearings', 'McMaster', 'BearingCo', 8.50, 25, 60, 8),
            
            # Fasteners & Hardware (R009)
            ('FA001', 'Hex Bolt M12x50', 'Fasteners', 'Grade 8', 'FastenCo', 2.50, 50, 150, 9),
            ('FA002', 'Lock Washer M12', 'Fasteners', 'Grade 8', 'FastenCo', 0.75, 100, 300, 9),
            ('FA003', 'Nylon Nut M12', 'Fasteners', 'Grade 8', 'FastenCo', 1.25, 80, 200, 9),
            
            # Seals & Gaskets (R010)
            ('SG001', 'O-Ring 1/4" NBR', 'Seals', 'Parker', 'SealTech', 1.50, 30, 80, 10),
            ('SG002', 'Gasket Sheet 1/16"', 'Seals', 'Garlock', 'SealTech', 25.00, 5, 15, 10),
            ('SG003', 'Lip Seal 1"', 'Seals', 'Chicago Rawhide', 'SealTech', 8.00, 15, 40, 10)
        ]
        
        for part_number, name, category, manufacturer, supplier, unit_price, min_stock, max_stock, rack_id in sample_parts:
            spare_part = SparePart(
                part_number=part_number,
                name=name,
                category=category,
                manufacturer=manufacturer,
                supplier=supplier,
                unit_price=unit_price,
                min_stock=min_stock,
                max_stock=max_stock,
                current_stock=max_stock,  # Start with max stock
                rack_id=rack_id
            )
            db.session.add(spare_part)
        
        db.session.commit()
        
        # Create some sample transactions
        sample_transactions = [
            ('IN', 10, 1, 'PO-2024-001', 'Initial stock'),
            ('OUT', 5, 1, 'WO-2024-001', 'Maintenance work'),
            ('IN', 15, 2, 'PO-2024-002', 'Restock'),
            ('OUT', 8, 2, 'WO-2024-002', 'Equipment repair'),
            ('ADJUST', 12, 3, 'INV-2024-001', 'Inventory adjustment')
        ]
        
        for trans_type, quantity, spare_part_id, ref_number, notes in sample_transactions:
            transaction = InventoryTransaction(
                transaction_type=trans_type,
                quantity=quantity,
                spare_part_id=spare_part_id,
                user_id=1,  # admin user
                reference_number=ref_number,
                notes=notes
            )
            db.session.add(transaction)
        
        db.session.commit()
        
        print("Database initialized successfully!")
        print(f"Created {len(racks)} racks")
        print(f"Created {len(sample_parts)} spare parts")
        print(f"Created {len(sample_transactions)} transactions")
        print("Admin user: admin / admin123")

if __name__ == '__main__':
    init_database() 