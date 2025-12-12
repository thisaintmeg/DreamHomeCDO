#!/usr/bin/env python3
"""
Database Setup Script
Creates all required databases and tables for DreamHomeCDO.
"""

import sys
import os
import mysql.connector
from mysql.connector import Error

# Add backend directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import MAIN_DB, BRANCH_DBS

def print_header(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def get_server_connection():
    """Get connection to MySQL server (without database)."""
    return mysql.connector.connect(
        host=MAIN_DB["host"],
        user=MAIN_DB["user"],
        password=MAIN_DB["password"],
        port=MAIN_DB["port"]
    )

def create_database(db_name):
    """Create a database if it doesn't exist."""
    try:
        conn = get_server_connection()
        cur = conn.cursor()
        cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci")
        conn.commit()
        cur.close()
        conn.close()
        print(f"✅ Database '{db_name}' created or already exists")
        return True
    except Error as e:
        print(f"❌ Error creating database '{db_name}': {e}")
        return False

def execute_sql_file(conn, sql_file_path):
    """Execute SQL file."""
    try:
        with open(sql_file_path, 'r', encoding='utf-8') as f:
            sql_content = f.read()
        
        cur = conn.cursor()
        
        # Remove MySQL-specific comments that might cause issues
        # Keep -- comments but remove /*! */ style comments
        import re
        # Remove /*!40101 ... */ style comments
        sql_content = re.sub(r'/\*!40101[^*]*\*+(?:[^/*][^*]*\*+)*/', '', sql_content)
        # Remove /* ... */ comments (but keep them if they're on single lines for readability)
        sql_content = re.sub(r'/\*[^*]*\*+(?:[^/*][^*]*\*+)*/', '', sql_content)
        
        # Split by semicolon, but handle multi-line statements
        statements = []
        current_statement = ""
        in_string = False
        string_char = None
        
        for char in sql_content:
            if char in ("'", '"', '`') and (not current_statement or current_statement[-1] != '\\'):
                if not in_string:
                    in_string = True
                    string_char = char
                elif char == string_char:
                    in_string = False
                    string_char = None
            
            current_statement += char
            
            if not in_string and char == ';':
                stmt = current_statement.strip()
                if stmt and not stmt.startswith('--'):
                    statements.append(stmt)
                current_statement = ""
        
        # Execute each statement
        executed = 0
        for statement in statements:
            if statement.strip() and not statement.strip().startswith('--'):
                try:
                    cur.execute(statement)
                    executed += 1
                except Error as e:
                    # Ignore errors for IF NOT EXISTS and duplicate key errors
                    error_msg = str(e).lower()
                    if "already exists" not in error_msg and "duplicate" not in error_msg:
                        # Only print non-ignorable errors
                        if "unknown database" not in error_msg:
                            print(f"⚠️  Warning executing statement: {e}")
        
        conn.commit()
        cur.close()
        print(f"✅ SQL file executed: {os.path.basename(sql_file_path)} ({executed} statements)")
        return True
    except FileNotFoundError:
        print(f"❌ SQL file not found: {sql_file_path}")
        return False
    except Error as e:
        print(f"❌ Error executing SQL file: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error executing SQL file: {e}")
        import traceback
        traceback.print_exc()
        return False

def setup_main_database():
    """Setup main database with all tables."""
    print_header("Setting Up Main Database")
    
    db_name = MAIN_DB["database"]
    
    # Create database
    if not create_database(db_name):
        return False
    
    # Connect to the database
    try:
        conn = mysql.connector.connect(
            host=MAIN_DB["host"],
            user=MAIN_DB["user"],
            password=MAIN_DB["password"],
            database=db_name,
            port=MAIN_DB["port"]
        )
        
        # Get project root directory
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sql_file = os.path.join(project_root, "Databases", "dreamhome_main.sql")
        
        if os.path.exists(sql_file):
            print(f"Found SQL file: {sql_file}")
            if not execute_sql_file(conn, sql_file):
                print("SQL file execution had issues, trying manual table creation...")
                create_main_tables(conn)
        else:
            print(f"⚠️  SQL file not found: {sql_file}")
            print("Creating tables manually...")
            create_main_tables(conn)
        
        # Verify tables were created
        cur = conn.cursor()
        cur.execute("SHOW TABLES")
        tables = [row[0] for row in cur.fetchall()]
        cur.close()
        print(f"Tables in database: {', '.join(tables) if tables else 'None'}")
        
        conn.close()
        return True
        
    except Error as e:
        print(f"❌ Error setting up main database: {e}")
        import traceback
        traceback.print_exc()
        return False

def create_main_tables(conn):
    """Create main database tables manually if SQL file is missing."""
    cur = conn.cursor()
    
    tables = {
        "Branch": """
            CREATE TABLE IF NOT EXISTS `Branch` (
              `branch_id` int(11) NOT NULL AUTO_INCREMENT,
              `branch_key` varchar(50) NOT NULL,
              `branch_name` varchar(255) NOT NULL,
              `street` varchar(255) DEFAULT NULL,
              `barangay` varchar(100) DEFAULT NULL,
              `city` varchar(100) DEFAULT NULL,
              `contact_number` varchar(20) DEFAULT NULL,
              `email` varchar(255) DEFAULT NULL,
              `date_created` datetime DEFAULT current_timestamp(),
              `is_active` tinyint(1) DEFAULT 1,
              PRIMARY KEY (`branch_id`),
              UNIQUE KEY `branch_key` (`branch_key`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Employee": """
            CREATE TABLE IF NOT EXISTS `Employee` (
              `employee_id` int(11) NOT NULL AUTO_INCREMENT,
              `first_name` varchar(100) NOT NULL,
              `last_name` varchar(100) NOT NULL,
              `middle_name` varchar(100) DEFAULT NULL,
              `email_address` varchar(255) NOT NULL,
              `password_hash` varchar(255) NOT NULL,
              `role` varchar(50) NOT NULL,
              `branch_key` varchar(50) DEFAULT NULL,
              `phone` varchar(20) DEFAULT NULL,
              `account_created` datetime DEFAULT current_timestamp(),
              `last_login` datetime DEFAULT NULL,
              `is_active` tinyint(1) DEFAULT 1,
              PRIMARY KEY (`employee_id`),
              UNIQUE KEY `email_address` (`email_address`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Users": """
            CREATE TABLE IF NOT EXISTS `Users` (
              `user_id` int(11) NOT NULL AUTO_INCREMENT,
              `fullname` varchar(100) NOT NULL,
              `email` varchar(100) NOT NULL,
              `password` varchar(255) NOT NULL,
              `phone` varchar(20) DEFAULT NULL,
              `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
              `last_login` timestamp NULL DEFAULT NULL,
              `is_active` tinyint(1) DEFAULT 1,
              PRIMARY KEY (`user_id`),
              UNIQUE KEY `email` (`email`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Transactions": """
            CREATE TABLE IF NOT EXISTS `Transactions` (
              `transaction_id` int(11) NOT NULL AUTO_INCREMENT,
              `branch_key` varchar(50) NOT NULL,
              `transaction_type` varchar(50) NOT NULL,
              `property_id` int(11) DEFAULT NULL,
              `customer_id` int(11) DEFAULT NULL,
              `owner_id` int(11) DEFAULT NULL,
              `amount` decimal(15,2) NOT NULL,
              `currency` varchar(3) DEFAULT 'PHP',
              `transaction_date` datetime NOT NULL,
              `status` varchar(50) DEFAULT 'pending',
              `payment_method` varchar(50) DEFAULT NULL,
              `reference_number` varchar(100) DEFAULT NULL,
              `notes` text DEFAULT NULL,
              `created_by` int(11) DEFAULT NULL,
              `date_created` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`transaction_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Events": """
            CREATE TABLE IF NOT EXISTS `Events` (
              `event_id` int(11) NOT NULL AUTO_INCREMENT,
              `branch_key` varchar(50) NOT NULL,
              `event_name` varchar(255) NOT NULL,
              `event_type` varchar(50) DEFAULT NULL,
              `description` text DEFAULT NULL,
              `event_date` datetime NOT NULL,
              `end_date` datetime DEFAULT NULL,
              `location` varchar(255) DEFAULT NULL,
              `organizer_id` int(11) DEFAULT NULL,
              `property_id` int(11) DEFAULT NULL,
              `max_attendees` int(11) DEFAULT NULL,
              `status` varchar(50) DEFAULT 'scheduled',
              `date_created` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`event_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """
    }
    
    for table_name, sql in tables.items():
        try:
            cur.execute(sql)
            print(f"✅ Table '{table_name}' created")
        except Error as e:
            print(f"⚠️  Table '{table_name}': {e}")
    
    conn.commit()
    cur.close()

def setup_branch_database(branch_key, branch_config):
    """Setup a branch database."""
    print_header(f"Setting Up Branch Database: {branch_key}")
    
    db_name = branch_config["database"]
    
    # Create database
    if not create_database(db_name):
        return False
    
    # Connect to the database
    try:
        conn = mysql.connector.connect(
            host=branch_config["host"],
            user=branch_config["user"],
            password=branch_config["password"],
            database=db_name,
            port=branch_config["port"]
        )
        
        # Get project root directory
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sql_file = os.path.join(project_root, "Databases", f"dreamhome_{branch_key}.sql")
        
        if os.path.exists(sql_file):
            print(f"Found SQL file: {sql_file}")
            if not execute_sql_file(conn, sql_file):
                print("SQL file execution had issues, trying manual table creation...")
                create_branch_tables(conn)
        else:
            print(f"⚠️  SQL file not found: {sql_file}")
            print("Creating tables manually...")
            create_branch_tables(conn)
        
        # Verify tables were created
        cur = conn.cursor()
        cur.execute("SHOW TABLES")
        tables = [row[0] for row in cur.fetchall()]
        cur.close()
        print(f"Tables in database: {', '.join(tables) if tables else 'None'}")
        
        conn.close()
        return True
        
    except Error as e:
        print(f"❌ Error setting up branch database '{branch_key}': {e}")
        import traceback
        traceback.print_exc()
        return False

def create_branch_tables(conn):
    """Create branch database tables manually if SQL file is missing."""
    cur = conn.cursor()
    
    tables = {
        "Property": """
            CREATE TABLE IF NOT EXISTS `Property` (
              `property_id` int(11) NOT NULL AUTO_INCREMENT,
              `owner_id` int(11) DEFAULT NULL,
              `title` varchar(255) NOT NULL,
              `description` text DEFAULT NULL,
              `price` decimal(15,2) NOT NULL,
              `listing_type` varchar(50) NOT NULL,
              `property_type` varchar(50) DEFAULT NULL,
              `bedrooms` int(11) DEFAULT NULL,
              `bathrooms` int(11) DEFAULT NULL,
              `floor_area` decimal(10,2) DEFAULT NULL,
              `lot_area` decimal(10,2) DEFAULT NULL,
              `barangay` varchar(100) DEFAULT NULL,
              `full_address` text DEFAULT NULL,
              `city` varchar(100) DEFAULT 'Cagayan de Oro',
              `status` varchar(50) DEFAULT 'available',
              `featured` tinyint(1) DEFAULT 0,
              `date_posted` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`property_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Property_Owner": """
            CREATE TABLE IF NOT EXISTS `Property_Owner` (
              `owner_id` int(11) NOT NULL AUTO_INCREMENT,
              `first_name` varchar(100) NOT NULL,
              `middle_name` varchar(100) DEFAULT NULL,
              `last_name` varchar(100) NOT NULL,
              `contact_number` varchar(20) DEFAULT NULL,
              `email_address` varchar(255) DEFAULT NULL,
              `barangay` varchar(100) DEFAULT NULL,
              `full_address` text DEFAULT NULL,
              `city` varchar(100) DEFAULT NULL,
              `password_hash` varchar(255) DEFAULT NULL,
              `date_registered` datetime DEFAULT current_timestamp(),
              `last_login` datetime DEFAULT NULL,
              `is_active` tinyint(1) DEFAULT 1,
              PRIMARY KEY (`owner_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Customer": """
            CREATE TABLE IF NOT EXISTS `Customer` (
              `customer_id` int(11) NOT NULL AUTO_INCREMENT,
              `first_name` varchar(100) NOT NULL,
              `middle_name` varchar(100) DEFAULT NULL,
              `last_name` varchar(100) NOT NULL,
              `contact_number` varchar(20) DEFAULT NULL,
              `email_address` varchar(255) DEFAULT NULL,
              `barangay` varchar(100) DEFAULT NULL,
              `full_address` text DEFAULT NULL,
              `city` varchar(100) DEFAULT NULL,
              `password_hash` varchar(255) DEFAULT NULL,
              `date_registered` datetime DEFAULT current_timestamp(),
              `last_login` datetime DEFAULT NULL,
              `is_active` tinyint(1) DEFAULT 1,
              PRIMARY KEY (`customer_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Appointment": """
            CREATE TABLE IF NOT EXISTS `Appointment` (
              `appointment_id` int(11) NOT NULL AUTO_INCREMENT,
              `property_id` int(11) NOT NULL,
              `customer_id` int(11) NOT NULL,
              `appointment_datetime` datetime NOT NULL,
              `duration_minutes` int(11) DEFAULT 60,
              `status` varchar(50) DEFAULT 'scheduled',
              `notes` text DEFAULT NULL,
              `created_by` int(11) DEFAULT NULL,
              `date_created` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`appointment_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """,
        "Message_Communication": """
            CREATE TABLE IF NOT EXISTS `Message_Communication` (
              `message_id` int(11) NOT NULL AUTO_INCREMENT,
              `customer_id` int(11) DEFAULT NULL,
              `owner_id` int(11) DEFAULT NULL,
              `employee_id` int(11) DEFAULT NULL,
              `property_id` int(11) DEFAULT NULL,
              `message_content` text NOT NULL,
              `sender_type` varchar(50) NOT NULL,
              `receiver_type` varchar(50) NOT NULL,
              `is_read` tinyint(1) DEFAULT 0,
              `timestamp` datetime DEFAULT current_timestamp(),
              PRIMARY KEY (`message_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        """
    }
    
    for table_name, sql in tables.items():
        try:
            cur.execute(sql)
            print(f"✅ Table '{table_name}' created")
        except Error as e:
            print(f"⚠️  Table '{table_name}': {e}")
    
    conn.commit()
    cur.close()

def verify_tables():
    """Verify that all required tables exist."""
    print_header("Verifying Tables")
    
    # Check main database tables
    main_tables = ["Branch", "Employee", "Users", "Transactions", "Events"]
    try:
        conn = mysql.connector.connect(
            host=MAIN_DB["host"],
            user=MAIN_DB["user"],
            password=MAIN_DB["password"],
            database=MAIN_DB["database"],
            port=MAIN_DB["port"]
        )
        cur = conn.cursor()
        cur.execute("SHOW TABLES")
        existing_tables = [row[0] for row in cur.fetchall()]
        
        print(f"\nMain Database ({MAIN_DB['database']}):")
        for table in main_tables:
            if table in existing_tables:
                print(f"  ✅ {table}")
            else:
                print(f"  ❌ {table} (missing)")
        
        cur.close()
        conn.close()
    except Error as e:
        print(f"❌ Error verifying main database: {e}")
    
    # Check branch database tables
    branch_tables = ["Property", "Property_Owner", "Customer", "Appointment", "Message_Communication"]
    for branch_key, branch_config in BRANCH_DBS.items():
        try:
            conn = mysql.connector.connect(
                host=branch_config["host"],
                user=branch_config["user"],
                password=branch_config["password"],
                database=branch_config["database"],
                port=branch_config["port"]
            )
            cur = conn.cursor()
            cur.execute("SHOW TABLES")
            existing_tables = [row[0] for row in cur.fetchall()]
            
            print(f"\nBranch Database ({branch_config['database']}):")
            for table in branch_tables:
                if table in existing_tables:
                    print(f"  ✅ {table}")
                else:
                    print(f"  ❌ {table} (missing)")
            
            cur.close()
            conn.close()
        except Error as e:
            print(f"❌ Error verifying branch database '{branch_key}': {e}")

def main():
    print_header("DreamHomeCDO Database Setup")
    
    # Test server connection first
    try:
        conn = get_server_connection()
        cur = conn.cursor()
        cur.execute("SELECT VERSION()")
        version = cur.fetchone()[0]
        cur.close()
        conn.close()
        print(f"✅ Connected to MySQL Server (version: {version})")
    except Error as e:
        print(f"❌ Cannot connect to MySQL server: {e}")
        print("\nPlease:")
        print("1. Ensure MySQL service is running")
        print("2. Check your .env file configuration")
        print("3. Run: python backend/setup_mysql.py")
        return
    
    # Setup main database
    if not setup_main_database():
        print("\n❌ Failed to setup main database")
        return
    
    # Setup branch databases
    success = True
    for branch_key, branch_config in BRANCH_DBS.items():
        if not setup_branch_database(branch_key, branch_config):
            success = False
    
    if not success:
        print("\n⚠️  Some branch databases failed to setup")
    
    # Verify tables
    verify_tables()
    
    print("\n" + "=" * 60)
    print("✅ Database setup complete!")
    print("\nNext steps:")
    print("1. Run: python backend/test_db_connection.py")
    print("2. Run: python backend/setup_admin.py")
    print("3. Run: python run.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
