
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


# Material Routes
@app.route('/api/materials', methods=['GET'])
@require_auth()
def get_materials():
    materials = Material.query.all()
    return jsonify({'materials': [material.to_dict() for material in materials]}), 200

@app.route('/api/materials', methods=['POST'])
@require_auth(roles=['Admin', 'Manager'])
def add_material():
    try:
        data = request.get_json()

        material = Material(
            name=data['name'],
            quantity=data['quantity'],
            unit=data['unit'],
            reorder_level=data['reorder_level'],
            cost_per_unit=data['cost_per_unit'],
            supplier=data.get('supplier', '')
        )

        db.session.add(material)
        db.session.commit()

        create_notification(session['user_id'], f"New material '{material.name}' added to inventory", 'success')

        return jsonify({
            'message': 'Material added successfully',
            'material': material.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/materials/<int:material_id>', methods=['PUT'])
@require_auth(roles=['Admin', 'Manager'])
def update_material(material_id):
    try:
        material = Material.query.get_or_404(material_id)
        data = request.get_json()

        material.name = data.get('name', material.name)
        material.quantity = data.get('quantity', material.quantity)
        material.unit = data.get('unit', material.unit)
        material.reorder_level = data.get('reorder_level', material.reorder_level)
        material.cost_per_unit = data.get('cost_per_unit', material.cost_per_unit)
        material.supplier = data.get('supplier', material.supplier)
        material.updated_at = datetime.utcnow()

        db.session.commit()

        # Check for low stock
        if material.is_low_stock:
            create_notification(session['user_id'], f"Low stock alert: {material.name} is below reorder level", 'warning')

        return jsonify({
            'message': 'Material updated successfully',
            'material': material.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/materials/low-stock', methods=['GET'])
@require_auth()
def get_low_stock_materials():
    materials = Material.query.filter(Material.quantity <= Material.reorder_level).all()
    return jsonify({'materials': [material.to_dict() for material in materials]}), 200

# Worker Routes
@app.route('/api/workers', methods=['GET'])
@require_auth()
def get_workers():
    workers = Worker.query.all()
    return jsonify({'workers': [worker.to_dict() for worker in workers]}), 200

@app.route('/api/workers', methods=['POST'])
@require_auth(roles=['Admin', 'Manager'])
def add_worker():
    try:
        data = request.get_json()

        worker = Worker(
            name=data['name'],
            role=data['role'],
            shift=data['shift'],
            email=data['email'],
            phone=data['phone'],
            hire_date=datetime.strptime(data['hire_date'], '%Y-%m-%d').date()
        )

        db.session.add(worker)
        db.session.commit()

        create_notification(session['user_id'], f"New worker '{worker.name}' added to the team", 'success')

        return jsonify({
            'message': 'Worker added successfully',
            'worker': worker.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/workers/<int:worker_id>', methods=['PUT'])
@require_auth(roles=['Admin', 'Manager'])
def update_worker(worker_id):
    try:
        worker = Worker.query.get_or_404(worker_id)
        data = request.get_json()

        worker.name = data.get('name', worker.name)
        worker.role = data.get('role', worker.role)
        worker.shift = data.get('shift', worker.shift)
        worker.email = data.get('email', worker.email)
        worker.phone = data.get('phone', worker.phone)
        worker.status = data.get('status', worker.status)

        if data.get('hire_date'):
            worker.hire_date = datetime.strptime(data['hire_date'], '%Y-%m-%d').date()

        db.session.commit()

        return jsonify({
            'message': 'Worker updated successfully',
            'worker': worker.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Order Routes
@app.route('/api/orders', methods=['GET'])
@require_auth()
def get_orders():
    orders = Order.query.all()
    return jsonify({'orders': [order.to_dict() for order in orders]}), 200

@app.route('/api/orders', methods=['POST'])
@require_auth(roles=['Admin', 'Manager'])
def add_order():
    try:
        data = request.get_json()

        order = Order(
            customer_id=data['customer_id'],
            delivery_date=datetime.strptime(data['delivery_date'], '%Y-%m-%d').date(),
            garment_type=data['garment_type'],
            quantity=data['quantity'],
            total_amount=data['total_amount']
        )

        db.session.add(order)
        db.session.commit()

        create_notification(session['user_id'], f"New order #{order.id} created for {order.quantity} {order.garment_type}(s)", 'success')

        return jsonify({
            'message': 'Order created successfully',
            'order': order.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/orders/<int:order_id>', methods=['PUT'])
@require_auth(roles=['Admin', 'Manager'])
def update_order(order_id):
    try:
        order = Order.query.get_or_404(order_id)
        data = request.get_json()

        old_status = order.status
        order.status = data.get('status', order.status)
        order.delivery_date = datetime.strptime(data['delivery_date'], '%Y-%m-%d').date() if data.get('delivery_date') else order.delivery_date
        order.total_amount = data.get('total_amount', order.total_amount)

        db.session.commit()

        if old_status != order.status:
            create_notification(session['user_id'], f"Order #{order.id} status updated to {order.status}", 'info')

        return jsonify({
            'message': 'Order updated successfully',
            'order': order.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/orders/<int:order_id>/status', methods=['GET'])
@require_auth()
def get_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    production = Production.query.filter_by(order_id=order_id).first()

    return jsonify({
        'order': order.to_dict(),
        'production': production.to_dict() if production else None
    }), 200

# Production Routes
@app.route('/api/production', methods=['GET'])
@require_auth()
def get_production():
    productions = Production.query.all()
    return jsonify({'productions': [production.to_dict() for production in productions]}), 200

@app.route('/api/production', methods=['POST'])
@require_auth(roles=['Admin', 'Manager'])
def add_production():
    try:
        data = request.get_json()

        production = Production(
            order_id=data['order_id'],
            garment_type=data['garment_type'],
            quantity=data['quantity'],
            start_date=datetime.strptime(data['start_date'], '%Y-%m-%d').date(),
            assigned_worker_id=data.get('assigned_worker_id'),
            current_stage=data.get('current_stage', 'Cutting')
        )

        db.session.add(production)

        # Update order status
        order = Order.query.get(data['order_id'])
        order.status = 'In Production'

        db.session.commit()

        create_notification(session['user_id'], f"Production started for Order #{order.id}", 'info')

        if production.assigned_worker_id:
            # Notify assigned worker
            create_notification(production.assigned_worker_id, f"You have been assigned to production task #{production.id}", 'info')

        return jsonify({
            'message': 'Production task created successfully',
            'production': production.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

@app.route('/api/production/<int:production_id>', methods=['PUT'])
@require_auth()
def update_production(production_id):
    try:
        production = Production.query.get_or_404(production_id)
        data = request.get_json()

        old_status = production.status
        old_stage = production.current_stage

        production.status = data.get('status', production.status)
        production.current_stage = data.get('current_stage', production.current_stage)
        production.assigned_worker_id = data.get('assigned_worker_id', production.assigned_worker_id)

        if data.get('end_date'):
            production.end_date = datetime.strptime(data['end_date'], '%Y-%m-%d').date()

        # If production is completed, update order status
        if production.status == 'Completed':
            order = Order.query.get(production.order_id)
            order.status = 'Quality Check'

        db.session.commit()

        if old_status != production.status or old_stage != production.current_stage:
            create_notification(session['user_id'], f"Production #{production.id} updated: {production.current_stage} - {production.status}", 'info')

        return jsonify({
            'message': 'Production updated successfully',
            'production': production.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Quality Control Routes
@app.route('/api/qc', methods=['GET'])
@require_auth()
def get_qc_records():
    qc_records = QualityControl.query.all()
    return jsonify({'qc_records': [qc.to_dict() for qc in qc_records]}), 200

@app.route('/api/qc', methods=['POST'])
@require_auth(roles=['Admin', 'Manager', 'QC Inspector'])
def add_qc_record():
    try:
        data = request.get_json()

        qc_record = QualityControl(
            production_id=data['production_id'],
            defect_count=data.get('defect_count', 0),
            qc_status=data['qc_status'],
            checked_by=session['user_id'],
            remarks=data.get('remarks', '')
        )

        db.session.add(qc_record)

        # Update production and order status based on QC result
        production = Production.query.get(data['production_id'])
        order = Order.query.get(production.order_id)

        if qc_record.qc_status == 'Pass':
            order.status = 'Completed'
        elif qc_record.qc_status == 'Fail':
            order.status = 'In Production'  # Back to production
            production.status = 'On Hold'
        else:  # Rework Needed
            production.status = 'In Progress'
            production.current_stage = 'Stitching'  # Reset to stitching stage

        db.session.commit()

        create_notification(session['user_id'], f"Quality check completed for Production #{production.id}: {qc_record.qc_status}", 
                          'success' if qc_record.qc_status == 'Pass' else 'warning')

        return jsonify({
            'message': 'Quality control record added successfully',
            'qc_record': qc_record.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

# Notification Routes
@app.route('/api/notifications', methods=['GET'])
@require_auth()
def get_notifications():
    notifications = Notification.query.filter_by(user_id=session['user_id']).order_by(Notification.created_at.desc()).all()
    return jsonify({'notifications': [notification.to_dict() for notification in notifications]}), 200

@app.route('/api/notifications/<int:notification_id>/read', methods=['PUT'])
@require_auth()
def mark_notification_read(notification_id):
    notification = Notification.query.get_or_404(notification_id)

    if notification.user_id != session['user_id']:
        return jsonify({'error': 'Unauthorized'}), 403

    notification.is_read = True
    db.session.commit()

    return jsonify({'message': 'Notification marked as read'}), 200

@app.route('/api/notifications/mark-all-read', methods=['PUT'])
@require_auth()
def mark_all_notifications_read():
    notifications = Notification.query.filter_by(user_id=session['user_id'], is_read=False).all()

    for notification in notifications:
        notification.is_read = True

    db.session.commit()

    return jsonify({'message': 'All notifications marked as read'}), 200

# Analytics Routes
@app.route('/api/analytics/dashboard', methods=['GET'])
@require_auth()
def get_dashboard_analytics():
    total_orders = Order.query.count()
    pending_orders = Order.query.filter_by(status='Pending').count()
    in_production = Order.query.filter_by(status='In Production').count()
    completed_orders = Order.query.filter_by(status='Completed').count()

    total_materials = Material.query.count()
    low_stock_materials = Material.query.filter(Material.quantity <= Material.reorder_level).count()

    total_workers = Worker.query.count()
    active_workers = Worker.query.filter_by(status='Active').count()

    recent_orders = Order.query.order_by(Order.created_at.desc()).limit(5).all()

    return jsonify({
        'orders': {
            'total': total_orders,
            'pending': pending_orders,
            'in_production': in_production,
            'completed': completed_orders
        },
        'materials': {
            'total': total_materials,
            'low_stock': low_stock_materials
        },
        'workers': {
            'total': total_workers,
            'active': active_workers
        },
        'recent_orders': [order.to_dict() for order in recent_orders]
    }), 200

@app.route('/api/analytics/production', methods=['GET'])
@require_auth()
def get_production_analytics():
    productions = Production.query.all()

    production_by_status = {}
    production_by_stage = {}

    for production in productions:
        production_by_status[production.status] = production_by_status.get(production.status, 0) + 1
        production_by_stage[production.current_stage] = production_by_stage.get(production.current_stage, 0) + 1

    return jsonify({
        'production_by_status': production_by_status,
        'production_by_stage': production_by_stage,
        'total_productions': len(productions)
    }), 200

@app.route('/api/analytics/quality', methods=['GET'])
@require_auth()
def get_quality_analytics():
    qc_records = QualityControl.query.all()

    quality_stats = {
        'Pass': 0,
        'Fail': 0,
        'Rework Needed': 0
    }

    total_defects = 0

    for qc in qc_records:
        quality_stats[qc.qc_status] = quality_stats.get(qc.qc_status, 0) + 1
        total_defects += qc.defect_count

    pass_rate = (quality_stats['Pass'] / len(qc_records)) * 100 if qc_records else 0

    return jsonify({
        'quality_stats': quality_stats,
        'total_defects': total_defects,
        'pass_rate': round(pass_rate, 2),
        'total_inspections': len(qc_records)
    }), 200

# Initialize database and create sample data
def init_db():
    with app.app_context():
        db.create_all()

        # Check if users already exist
        if User.query.count() == 0:
            # Create sample users
            users_data = [
                {'username': 'admin', 'email': 'admin@company.com', 'password': 'admin123', 'role': 'Admin'},
                {'username': 'manager', 'email': 'manager@company.com', 'password': 'manager123', 'role': 'Manager'},
                {'username': 'worker1', 'email': 'worker1@company.com', 'password': 'worker123', 'role': 'Worker'},
                {'username': 'qc_inspector', 'email': 'qc@company.com', 'password': 'qc123', 'role': 'QC Inspector'}
            ]

            for user_data in users_data:
                user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    role=user_data['role']
                )
                user.set_password(user_data['password'])
                db.session.add(user)

            # Create sample customers
            customers_data = [
                {'name': 'Fashion House Ltd', 'email': 'orders@fashionhouse.com', 'phone': '+1234567890', 'address': '123 Fashion St'},
                {'name': 'Retail Chain Inc', 'email': 'procurement@retailchain.com', 'phone': '+1234567891', 'address': '456 Retail Ave'}
            ]

            for customer_data in customers_data:
                customer = Customer(**customer_data)
                db.session.add(customer)

            # Create sample materials
            materials_data = [
                {'name': 'Cotton Fabric', 'quantity': 500, 'unit': 'meters', 'reorder_level': 100, 'cost_per_unit': 5.50, 'supplier': 'Textile Co'},
                {'name': 'Polyester Thread', 'quantity': 50, 'unit': 'rolls', 'reorder_level': 10, 'cost_per_unit': 2.25, 'supplier': 'Thread Ltd'},
                {'name': 'Buttons', 'quantity': 1000, 'unit': 'pieces', 'reorder_level': 200, 'cost_per_unit': 0.15, 'supplier': 'Button Factory'},
                {'name': 'Zippers', 'quantity': 45, 'unit': 'pieces', 'reorder_level': 50, 'cost_per_unit': 1.25, 'supplier': 'Zipper Co'}
            ]

            for material_data in materials_data:
                material = Material(**material_data)
                db.session.add(material)

            # Create sample workers
            workers_data = [
                {'name': 'John Smith', 'role': 'Cutter', 'shift': 'Morning', 'email': 'john@company.com', 'phone': '+1111111111', 'hire_date': datetime(2023, 1, 15).date()},
                {'name': 'Sarah Johnson', 'role': 'Tailor', 'shift': 'Evening', 'email': 'sarah@company.com', 'phone': '+2222222222', 'hire_date': datetime(2023, 2, 20).date()},
                {'name': 'Mike Wilson', 'role': 'QC Inspector', 'shift': 'Morning', 'email': 'mike@company.com', 'phone': '+3333333333', 'hire_date': datetime(2023, 3, 10).date()}
            ]

            for worker_data in workers_data:
                worker = Worker(**worker_data)
                db.session.add(worker)

            db.session.commit()
            print("✅ Sample data created successfully!")

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)
