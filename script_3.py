# Create a startup script for easy launch
startup_script = '''#!/usr/bin/env python3
"""
Garment Production Tracking System Startup Script
This script sets up and launches the application with proper initialization
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.9 or higher"""
    if sys.version_info < (3, 9):
        print("❌ Python 3.9 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import flask
        import flask_sqlalchemy
        import flask_cors
        import werkzeug
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements.txt")
        return False

def setup_database():
    """Initialize the database if it doesn't exist"""
    if not os.path.exists('garment_production.db'):
        print("🔄 Initializing database...")
        try:
            from app import init_db
            init_db()
            print("✅ Database initialized with sample data")
        except Exception as e:
            print(f"❌ Database initialization failed: {e}")
            return False
    else:
        print("✅ Database already exists")
    return True

def main():
    """Main function to start the application"""
    print("🚀 Starting Garment Production Tracking System...")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Setup database
    if not setup_database():
        return
    
    print("=" * 50)
    print("🌐 Application starting at: http://localhost:5000")
    print("📱 Frontend Interface: http://localhost:5000")
    print("🔗 API Base URL: http://localhost:5000/api")
    print()
    print("👤 Demo Login Credentials:")
    print("   Admin: admin/admin123")
    print("   Manager: manager/manager123") 
    print("   Worker: worker1/worker123")
    print("   QC Inspector: qc_inspector/qc123")
    print()
    print("⚡ Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Import and run the Flask app
        from app import app
        app.run(debug=True, port=5000, host='0.0.0.0')
    except KeyboardInterrupt:
        print("\\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")

if __name__ == "__main__":
    main()
'''

with open('run.py', 'w') as f:
    f.write(startup_script)

print("✅ Created run.py - Easy startup script")

# Create a batch file for Windows users
windows_batch = '''@echo off
echo Starting Garment Production Tracking System...
python run.py
pause
'''

with open('run.bat', 'w') as f:
    f.write(windows_batch)

print("✅ Created run.bat - Windows batch file")

# Create a shell script for Linux/Mac users  
linux_shell = '''#!/bin/bash
echo "Starting Garment Production Tracking System..."
python3 run.py
'''

with open('run.sh', 'w') as f:
    f.write(linux_shell)

print("✅ Created run.sh - Linux/Mac shell script")

# Create a simple configuration file
config_file = '''# Garment Production Tracking System Configuration

# Database Configuration
DATABASE_URL = "sqlite:///garment_production.db"
# For PostgreSQL: "postgresql://username:password@localhost/dbname"
# For MySQL: "mysql://username:password@localhost/dbname"

# Security Configuration
SECRET_KEY = "your-secret-key-here-change-in-production"
SESSION_TIMEOUT_HOURS = 4

# Server Configuration
DEBUG_MODE = True
HOST = "0.0.0.0"
PORT = 5000

# Email Configuration (for notifications)
SMTP_SERVER = ""
SMTP_PORT = 587
SMTP_USERNAME = ""
SMTP_PASSWORD = ""
ENABLE_EMAIL_NOTIFICATIONS = False

# Notification Settings
ENABLE_LOW_STOCK_ALERTS = True
ENABLE_PRODUCTION_ALERTS = True
ENABLE_QUALITY_ALERTS = True

# File Upload Settings
MAX_FILE_SIZE_MB = 10
ALLOWED_EXTENSIONS = ["jpg", "jpeg", "png", "pdf", "doc", "docx"]
'''

with open('config.py', 'w') as f:
    f.write(config_file)

print("✅ Created config.py - Configuration file")

print("\n🎉 Complete Garment Production Tracking System created!")
print("\nFiles created:")
print("📁 Backend:")
print("   - app.py (Main Flask application)")
print("   - requirements.txt (Python dependencies)")
print("   - config.py (Configuration settings)")
print("   - run.py (Startup script)")
print("   - run.bat (Windows launcher)")
print("   - run.sh (Linux/Mac launcher)")
print("📁 Documentation:")
print("   - README.md (Complete setup guide)")

print("\n🚀 To start the application:")
print("1. Install dependencies: pip install -r requirements.txt")
print("2. Run the application: python run.py")
print("3. Open browser: http://localhost:5000")
print("4. Login with demo credentials (see README.md)")