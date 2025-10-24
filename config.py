# Garment Production Tracking System Configuration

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
