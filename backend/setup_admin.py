#!/usr/bin/env python3
"""
Setup Admin User Script
Creates or updates the default admin user with proper password hashing.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from werkzeug.security import generate_password_hash
from db import get_main_connection

def setup_admin():
    """Set up or update admin user."""
    print("=" * 60)
    print("DreamHomeCDO Admin User Setup")
    print("=" * 60)
    print()
    
    # Get admin details
    email = input("Enter admin email (default: admin@gmail.com): ").strip() or "admin@gmail.com"
    password = input("Enter admin password: ").strip()
    
    if not password:
        print("❌ Password cannot be empty!")
        sys.exit(1)
    
    # Confirm password
    password_confirm = input("Confirm password: ").strip()
    
    if password != password_confirm:
        print("❌ Passwords do not match!")
        sys.exit(1)
    
    # Generate password hash
    password_hash = generate_password_hash(password)
    
    try:
        conn = get_main_connection()
        cur = conn.cursor(dictionary=True)
        
        # Check if admin exists
        cur.execute("""
            SELECT employee_id, email_address 
            FROM Employee 
            WHERE email_address = %s
        """, (email,))
        existing = cur.fetchone()
        
        if existing:
            # Update existing admin
            cur.execute("""
                UPDATE Employee 
                SET password_hash = %s, is_active = 1
                WHERE email_address = %s
            """, (password_hash, email))
            print(f"✅ Updated admin user: {email}")
        else:
            # Create new admin
            cur.execute("""
                INSERT INTO Employee 
                (first_name, last_name, email_address, password_hash, role, branch_key, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, 1)
            """, ("Super", "Admin", email, password_hash, "admin", "main"))
            print(f"✅ Created admin user: {email}")
        
        # Also update Admin table for backward compatibility
        cur.execute("SELECT admin_id FROM Admin WHERE email_address = %s", (email,))
        admin_exists = cur.fetchone()
        
        if admin_exists:
            cur.execute("""
                UPDATE Admin 
                SET password_hash = %s
                WHERE email_address = %s
            """, (password_hash, email))
        else:
            cur.execute("""
                INSERT INTO Admin 
                (first_name, last_name, email_address, password_hash, role, branch_key)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, ("Super", "Admin", email, password_hash, "admin", "main"))
        
        conn.commit()
        cur.close()
        conn.close()
        
        print()
        print("=" * 60)
        print("✅ Admin user setup complete!")
        print()
        print(f"Login credentials:")
        print(f"  Email: {email}")
        print(f"  Password: (the password you entered)")
        print()
        print("⚠️  Please keep these credentials secure!")
        
    except Exception as e:
        print(f"❌ Error setting up admin: {e}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        setup_admin()
    except KeyboardInterrupt:
        print("\n\n❌ Setup cancelled by user")
        sys.exit(1)

