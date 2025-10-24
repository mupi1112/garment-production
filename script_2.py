# Create requirements.txt file
requirements_content = '''Flask==2.3.3
Flask-SQLAlchemy==3.1.1
Flask-CORS==4.0.0
Werkzeug==2.3.7
python-dateutil==2.8.2
'''

with open('requirements.txt', 'w') as f:
    f.write(requirements_content)

print("✅ Created requirements.txt")

# Create README.md file with setup instructions
readme_content = '''# Garment Production Tracking System

A comprehensive full-stack web application for managing garment production with real-time tracking, inventory management, quality control, and analytics.

## Features

### 🔐 Authentication & Security
- Role-based access control (Admin, Manager, Worker, QC Inspector)
- Secure password hashing with Werkzeug
- Session management with timeout
- CSRF protection and input validation

### 📊 Dashboard & Analytics
- Real-time production metrics
- Order status tracking
- Inventory levels and alerts
- Quality control statistics
- Worker performance analytics

### 🏭 Production Management
- Order management (CRUD operations)
- Customer database
- Material inventory tracking
- Worker assignment and scheduling
- Production stage monitoring
- Quality control inspections

### 🔔 Notification System
- Real-time notifications for:
  - New orders
  - Low inventory alerts
  - Production updates
  - Quality control results
  - Worker assignments

## Technology Stack

### Backend
- **Python 3.9+**
- **Flask** - Web framework
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Database (easily replaceable with PostgreSQL/MySQL)
- **Flask-CORS** - Cross-origin resource sharing

### Frontend
- **HTML5** - Structure
- **CSS3** - Modern responsive styling
- **JavaScript** - Interactive functionality
- **Chart.js** - Data visualization
- **Font Awesome** - Icons

## Installation & Setup

### Prerequisites
- Python 3.9 or higher
- pip (Python package installer)

### Step 1: Clone or Download
```bash
# If using git
git clone <repository-url>
cd garment-production-tracking

# Or download and extract the files
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\\Scripts\\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

### Demo Login Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Manager | manager | manager123 |
| Worker | worker1 | worker123 |
| QC Inspector | qc_inspector | qc123 |

### User Roles & Permissions

#### 👑 Admin
- Full access to all features
- User management
- System configuration
- All CRUD operations

#### 👨‍💼 Manager
- Order management
- Customer management
- Material inventory
- Worker assignment
- Production monitoring
- Reporting and analytics

#### 👷 Worker
- View assigned tasks
- Update production status
- View personal schedule
- Limited notifications

#### 🔍 QC Inspector
- Quality control inspections
- Defect logging
- QC reporting
- Production quality metrics

## API Endpoints

### Authentication
- `POST /api/login` - User login
- `POST /api/logout` - User logout
- `GET /api/user/profile` - Get current user profile

### Customers
- `GET /api/customers` - List all customers
- `POST /api/customers` - Add new customer
- `PUT /api/customers/<id>` - Update customer
- `DELETE /api/customers/<id>` - Delete customer

### Orders
- `GET /api/orders` - List all orders
- `POST /api/orders` - Create new order
- `PUT /api/orders/<id>` - Update order
- `GET /api/orders/<id>/status` - Get order status

### Materials
- `GET /api/materials` - List all materials
- `POST /api/materials` - Add new material
- `PUT /api/materials/<id>` - Update material
- `GET /api/materials/low-stock` - Get low stock materials

### Workers
- `GET /api/workers` - List all workers
- `POST /api/workers` - Add new worker
- `PUT /api/workers/<id>` - Update worker

### Production
- `GET /api/production` - List production tasks
- `POST /api/production` - Create production task
- `PUT /api/production/<id>` - Update production

### Quality Control
- `GET /api/qc` - List QC records
- `POST /api/qc` - Add QC inspection
- `PUT /api/qc/<id>` - Update QC record

### Notifications
- `GET /api/notifications` - Get user notifications
- `PUT /api/notifications/<id>/read` - Mark notification as read
- `PUT /api/notifications/mark-all-read` - Mark all as read

### Analytics
- `GET /api/analytics/dashboard` - Dashboard metrics
- `GET /api/analytics/production` - Production analytics
- `GET /api/analytics/quality` - Quality analytics

## Database Schema

The application uses SQLite database with the following tables:

- **users** - User authentication and roles
- **customers** - Customer information
- **orders** - Order tracking
- **materials** - Inventory management
- **workers** - Employee records
- **production** - Production tasks
- **quality_control** - QC inspections
- **notifications** - System notifications

## Security Features

✅ **Password Hashing** - Werkzeug security
✅ **Session Management** - Flask sessions with timeout
✅ **Role-Based Access** - Granular permissions
✅ **Input Validation** - Server-side validation
✅ **SQL Injection Prevention** - Parameterized queries
✅ **CORS Protection** - Controlled cross-origin requests

## Customization

### Adding New User Roles
1. Update the `User` model in `app.py`
2. Add role to the enum list
3. Update `require_auth` decorator
4. Modify frontend role checking

### Database Migration
To switch from SQLite to PostgreSQL/MySQL:
1. Update `SQLALCHEMY_DATABASE_URI` in `app.py`
2. Install appropriate database driver
3. Run `init_db()` function

### Frontend Customization
- Modify `style.css` for visual changes
- Update `app.js` for functionality changes
- Add new pages in `index.html`

## Troubleshooting

### Common Issues

1. **Port 5000 already in use**
   ```bash
   # Change port in app.py
   app.run(debug=True, port=5001)
   ```

2. **Database errors**
   ```bash
   # Delete existing database and restart
   rm garment_production.db
   python app.py
   ```

3. **Module not found errors**
   ```bash
   # Ensure virtual environment is activated
   pip install -r requirements.txt
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

For support and questions:
- Check the troubleshooting section
- Review API documentation
- Examine browser console for frontend errors
- Check Flask logs for backend errors

## License

This project is licensed under the MIT License.

---

**Built with ❤️ for efficient garment production management**
'''

with open('README.md', 'w') as f:
    f.write(readme_content)

print("✅ Created README.md with comprehensive documentation")