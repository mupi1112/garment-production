#!/usr/bin/env python3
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
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")

if __name__ == "__main__":
    main()
