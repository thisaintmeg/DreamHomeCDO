#!/usr/bin/env python3
"""
Main entry point for DreamHomeCDO application
Run this file to start the Flask server
"""
import os
import sys

# Set Flask environment variable to prevent reloader issues
os.environ['FLASK_APP'] = 'backend/app.py'

# Add backend directory to path
backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend')
sys.path.insert(0, backend_dir)

# Change to backend directory for proper template/static resolution
original_cwd = os.getcwd()
os.chdir(backend_dir)

from app import app
import config

if __name__ == "__main__":
    print("=" * 60)
    print("DreamHomeCDO - Real Estate Management System")
    print("=" * 60)
    print(f"Running in {'DEBUG' if config.DEBUG else 'PRODUCTION'} mode")
    print(f"Server starting at http://0.0.0.0:5000")
    print("=" * 60)
    # Run with reloader disabled to avoid path issues when running from root
    # For auto-reload, run directly: cd backend && python app.py
    app.run(debug=config.DEBUG, host='0.0.0.0', port=5000, use_reloader=False)

