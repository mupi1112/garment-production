# Continue the Flask app with remaining routes
additional_routes = '''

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
'''

# Append the additional routes to the app.py file
with open('app.py', 'a') as f:
    f.write(additional_routes)

print("✅ Added all API routes to app.py")