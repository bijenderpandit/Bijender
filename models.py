from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

# Create db instance
db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    mobile_number = db.Column(db.String(15), nullable=True)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default='user')  # admin, user, manager
    reset_token = db.Column(db.String(100), nullable=True)
    reset_token_expiry = db.Column(db.DateTime, nullable=True)
    otp_code = db.Column(db.String(6), nullable=True)
    otp_expiry = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Rack(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    rack_number = db.Column(db.String(10), unique=True, nullable=False)
    rack_name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100))
    capacity = db.Column(db.Integer, default=100)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    spare_parts = db.relationship('SparePart', backref='rack', lazy=True)

class SparePart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    part_number = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(100))
    manufacturer = db.Column(db.String(100))
    supplier = db.Column(db.String(100))
    unit_price = db.Column(db.Float, default=0.0)
    min_stock = db.Column(db.Integer, default=0)
    max_stock = db.Column(db.Integer, default=100)
    current_stock = db.Column(db.Integer, default=0)
    rack_id = db.Column(db.Integer, db.ForeignKey('rack.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    transactions = db.relationship('InventoryTransaction', backref='spare_part', lazy=True)

class WaterManagement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    stp_consumption_kl = db.Column(db.Float, default=0.0)
    stp_ph = db.Column(db.Float)
    stp_tds = db.Column(db.Float)
    etp_consumption_kl = db.Column(db.Float, default=0.0)
    etp_ph = db.Column(db.Float)
    etp_tds = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'date': self.date.strftime('%Y-%m-%d') if self.date else None,
            'stp_consumption_kl': self.stp_consumption_kl or 0,
            'stp_ph': self.stp_ph,
            'stp_tds': self.stp_tds,
            'etp_consumption_kl': self.etp_consumption_kl or 0,
            'etp_ph': self.etp_ph,
            'etp_tds': self.etp_tds
        }

class EnergyManagement(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    location = db.Column(db.String(100))  # Location/Plant name
    energy_type = db.Column(db.String(50))  # Electricity, Diesel, Gas, etc.
    consumption = db.Column(db.Float, default=0.0)  # Consumption value
    unit = db.Column(db.String(20))  # kWh, Liters, etc.
    cost = db.Column(db.Float)  # Cost in ₹
    machine_equipment = db.Column(db.String(200))  # Machine/Equipment name
    remarks = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'date': self.date.strftime('%Y-%m-%d') if self.date else None,
            'location': self.location,
            'energy_type': self.energy_type,
            'consumption': self.consumption or 0,
            'unit': self.unit,
            'cost': self.cost,
            'machine_equipment': self.machine_equipment,
            'remarks': self.remarks
        }

class Machine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    transactions = db.relationship('InventoryTransaction', backref='machine', lazy=True)

class InventoryTransaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    transaction_type = db.Column(db.String(20), nullable=False)  # IN, OUT, ADJUST
    quantity = db.Column(db.Integer, nullable=False)
    spare_part_id = db.Column(db.Integer, db.ForeignKey('spare_part.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    machine_id = db.Column(db.Integer, db.ForeignKey('machine.id'), nullable=True)
    reference_number = db.Column(db.String(50))
    notes = db.Column(db.Text)
    transaction_date = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    user = db.relationship('User', backref='transactions') 


class ConsumableItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sr_no = db.Column(db.Integer)
    sap_location = db.Column(db.String(100))
    sap_code = db.Column(db.String(100))
    item_description = db.Column(db.String(255))
    qty = db.Column(db.Integer, default=0)
    unit_price = db.Column(db.Float, default=0.0)
    total_value = db.Column(db.Float, default=0.0)
    remark = db.Column(db.String(255))
    month = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class CriticalSpare(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    machine_name = db.Column(db.String(150), nullable=False)
    part_number = db.Column(db.String(100), nullable=False)
    part_name = db.Column(db.String(255), nullable=False)
    available_qty = db.Column(db.Float, default=0.0)
    required_qty = db.Column(db.Float, default=0.0)
    remark = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)