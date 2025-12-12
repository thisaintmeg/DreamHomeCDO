"""
DreamHomeCDO Configuration
Loads database settings from environment variables with fallback defaults.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Main Database Configuration
MAIN_DB = {
    "host": os.environ.get("DB_HOST", "127.0.0.1"),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
    "database": os.environ.get("DB_NAME", "dreamhome_main"),
    "port": int(os.environ.get("DB_PORT", 3306))
}

# Branch Database Configurations
BRANCH_DBS = {
    "pueblo": {
        "host": os.environ.get("DB_HOST", "127.0.0.1"),
        "user": os.environ.get("DB_USER", "root"),
        "password": os.environ.get("DB_PASSWORD", ""),
        "database": os.environ.get("DB_PUEBLO_NAME", "dreamhome_pueblo"),
        "port": int(os.environ.get("DB_PORT", 3306))
    },
    "lapasan": {
        "host": os.environ.get("DB_HOST", "127.0.0.1"),
        "user": os.environ.get("DB_USER", "root"),
        "password": os.environ.get("DB_PASSWORD", ""),
        "database": os.environ.get("DB_LAPASAN_NAME", "dreamhome_lapasan"),
        "port": int(os.environ.get("DB_PORT", 3306))
    }
}

# Flask Application Configuration
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
DEBUG = os.environ.get("FLASK_DEBUG", "False").lower() == "true"
SESSION_LIFETIME_HOURS = int(os.environ.get("SESSION_LIFETIME_HOURS", 4))

# Database Connection Pool Settings
DB_POOL_SIZE = int(os.environ.get("DB_POOL_SIZE", 5))
DB_MAX_OVERFLOW = int(os.environ.get("DB_MAX_OVERFLOW", 10))
