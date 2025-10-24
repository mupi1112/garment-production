# Create the main Flask application file
app_py_content = '''
from flask import Flask, request, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import secrets
import os

app = Flask(__name__)
CORS(app, supports_credentials=True)

# Configuration
app.config['SECRET_KEY'] = secrets.token_hex(16)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///garment_production.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SESSION_PERMANENT'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=4)

db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('Admin', 'Manager', 'Worker', 'QC Inspector'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='Active')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'status': self.status
        }

class Customer(db.Model):
    __tablename__ = 'customers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Material(db.Model):
    __tablename__ = 'materials'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    quantity = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(50), nullable=False)
    reorder_level = db.Column(db.Float, nullable=False)
    cost_per_unit = db.Column(db.Float, nullable=False)
    supplier = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    @property
    def is_low_stock(self):
        return self.quantity <= self.reorder_level
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'quantity': self.quantity,
            'unit': self.unit,
            'reorder_level': self.reorder_level,
            'cost_per_unit': self.cost_per_unit,
            'supplier': self.supplier,
            'is_low_stock': self.is_low_stock,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Worker(db.Model):
    __tablename__ = 'workers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('Cutter', 'Tailor', 'Stitcher', 'QC Inspector', 'Supervisor', 'Finisher'), nullable=False)
    shift = db.Column(db.Enum('Morning', 'Evening', 'Night'), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    hire_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.Enum('Active', 'Inactive', 'On Leave'), default='Active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'role': self.role,
            'shift': self.shift,
            'email': self.email,
            'phone': self.phone,
            'hire_date': self.hire_date.isoformat() if self.hire_date else None,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Order(db.Model):
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'), nullable=False)
    order_date = db.Column(db.Date, default=datetime.utcnow().date())
    delivery_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.Enum('Pending', 'In Production', 'Quality Check', 'Completed', 'Shipped', 'Delivered'), default='Pending')
    total_amount = db.Column(db.Float, nullable=False)
    garment_type = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    customer = db.relationship('Customer', backref='orders')
    
    def to_dict(self):
        return {
            'id': self.id,
            'customer_id': self.customer_id,
            'customer_name': self.customer.name if self.customer else None,
            'order_date': self.order_date.isoformat() if self.order_date else None,
            'delivery_date': self.delivery_date.isoformat() if self.delivery_date else None,
            'status': self.status,
            'total_amount': self.total_amount,
            'garment_type': self.garment_type,
            'quantity': self.quantity,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Production(db.Model):
    __tablename__ = 'production'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    garment_type = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=True)
    status = db.Column(db.Enum('Not Started', 'In Progress', 'Completed', 'On Hold'), default='Not Started')
    assigned_worker_id = db.Column(db.Integer, db.ForeignKey('workers.id'), nullable=True)
    current_stage = db.Column(db.Enum('Cutting', 'Stitching', 'Printing', 'Quality Check', 'Finishing', 'Packaging'), default='Cutting')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    order = db.relationship('Order', backref='production')
    worker = db.relationship('Worker', backref='assigned_productions')
    
    def to_dict(self):
        return {
            'id': self.id,
            'order_id': self.order_id,
            'garment_type': self.garment_type,
            'quantity': self.quantity,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'status': self.status,
            'assigned_worker_id': self.assigned_worker_id,
            'worker_name': self.worker.name if self.worker else None,
            'current_stage': self.current_stage,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class QualityControl(db.Model):
    __tablename__ = 'quality_control'
    
    id = db.Column(db.Integer, primary_key=True)
    production_id = db.Column(db.Integer, db.ForeignKey('production.id'), nullable=False)
    defect_count = db.Column(db.Integer, default=0)
    qc_status = db.Column(db.Enum('Pass', 'Fail', 'Rework Needed'), nullable=False)
    checked_by = db.Column(db.Integer, db.ForeignKey('workers.id'), nullable=False)
    check_date = db.Column(db.DateTime, default=datetime.utcnow)
    remarks = db.Column(db.Text, nullable=True)
    
    # Relationships
    production = db.relationship('Production', backref='quality_checks')
    inspector = db.relationship('Worker', backref='quality_inspections')
    
    def to_dict(self):
        return {
            'id': self.id,
            'production_id': self.production_id,
            'defect_count': self.defect_count,
            'qc_status': self.qc_status,
            'checked_by': self.checked_by,
            'inspector_name': self.inspector.name if self.inspector else None,
            'check_date': self.check_date.isoformat() if self.check_date else None,
            'remarks': self.remarks
        }

class Notification(db.Model):
    __tablename__ = 'notifications'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    message = db.Column(db.Text, nullable=False)
    type = db.Column(db.Enum('info', 'success', 'warning', 'error'), default='info')
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    user = db.relationship('User', backref='notifications')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'message': self.message,
            'type': self.type,
            'is_read': self.is_read,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

# Helper function to check authentication
def require_auth(roles=None):
    def decorator(f):
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return jsonify({'error': 'Authentication required'}), 401
            
            if roles:
                user = User.query.get(session['user_id'])
                if user.role not in roles:
                    return jsonify({'error': 'Insufficient permissions'}), 403
            
            return f(*args, **kwargs)
        decorated_function.__name__ = f.__name__
        return decorated_function
    return decorator

# Helper function to create notifications
def create_notification(user_id, message, notification_type='info'):
    notification = Notification(
        user_id=user_id,
        message=message,
        type=notification_type
    )
    db.session.add(notification)
    db.session.commit()

# Authentication Routes
@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            session.permanent = True
            
            return jsonify({
                'message': 'Login successful',
                'user': user.to_dict()
            }), 200
        else:
            return jsonify({'error': 'Invalid credentials'}), 401
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logout successful'}), 200

@app.route('/api/user/profile', methods=['GET'])
@require_auth()
def get_profile():
    user = User.query.get(session['user_id'])
    return jsonify({'user': user.to_dict()}), 200

# Customer Routes
@app.route('/api/customers', methods=['GET'])
@require_auth()
def get_customers():
    customers = Customer.query.all()
    return jsonify({'customers': [customer.to_dict() for customer in customers]}), 200

@app.route('/api/customers', methods=['POST'])
@require_auth(roles=['Admin', 'Manager'])
def add_customer():
    try:
        data = request.get_json()
        
        customer = Customer(
            name=data['name'],
            email=data['email'],
            phone=data['phone'],
            address=data.get('address', '')
        )
        
        db.session.add(customer)
        db.session.commit()
        
        # Create notification
        create_notification(session['user_id'], f"New customer '{customer.name}' added successfully", 'success')
        
        return jsonify({
            'message': 'Customer added successfully',
            'customer': customer.to_dict()
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/customers/<int:customer_id>', methods=['PUT'])
@require_auth(roles=['Admin', 'Manager'])
def update_customer(customer_id):
    try:
        customer = Customer.query.get_or_404(customer_id)
        data = request.get_json()
        
        customer.name = data.get('name', customer.name)
        customer.email = data.get('email', customer.email)
        customer.phone = data.get('phone', customer.phone)
        customer.address = data.get('address', customer.address)
        
        db.session.commit()
        
        create_notification(session['user_id'], f"Customer '{customer.name}' updated successfully", 'success')
        
        return jsonify({
            'message': 'Customer updated successfully',
            'customer': customer.to_dict()
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/customers/<int:customer_id>', methods=['DELETE'])
@require_auth(roles=['Admin'])
def delete_customer(customer_id):
    try:
        customer = Customer.query.get_or_404(customer_id)
        
        # Check if customer has orders
        if customer.orders:
            return jsonify({'error': 'Cannot delete customer with existing orders'}), 400
        
        db.session.delete(customer)
        db.session.commit()
        
        create_notification(session['user_id'], f"Customer '{customer.name}' deleted successfully", 'warning')
        
        return jsonify({'message': 'Customer deleted successfully'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400
'''

# Write the main app file
with open('app.py', 'w') as f:
    f.write(app_py_content)

print("✅ Created app.py - Main Flask application file")