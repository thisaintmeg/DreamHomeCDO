#!/usr/bin/env python3
"""
Direct Table Creation Script
Creates all required tables directly without relying on SQL file parsing.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import mysql.connector
from mysql.connector import Error
from config import MAIN_DB, BRANCH_DBS

def print_header(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def create_main_tables():
    """Create all main database tables."""
    print_header("Creating Main Database Tables")
    
    try:
        conn = mysql.connector.connect(
            host=MAIN_DB["host"],
            user=MAIN_DB["user"],
            password=MAIN_DB["password"],
            database=MAIN_DB["database"],
            port=MAIN_DB["port"]
        )
        cur = conn.cursor()
        
        # Branch table
        cur.execute("""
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
              UNIQUE KEY `branch_key` (`branch_key`),
              KEY `idx_is_active` (`is_active`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Branch table created")
        
        # Employee table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Employee` (
              `employee_id` int(11) NOT NULL AUTO_INCREMENT,
              `first_name` varchar(100) NOT NULL,
              `last_name` varchar(100) NOT NULL,
              `middle_name` varchar(100) DEFAULT NULL,
              `email_address` varchar(255) NOT NULL,
              `password_hash` varchar(255) NOT NULL,
              `role` varchar(50) NOT NULL COMMENT 'admin, manager, staff',
              `branch_key` varchar(50) DEFAULT NULL,
              `phone` varchar(20) DEFAULT NULL,
              `account_created` datetime DEFAULT current_timestamp(),
              `last_login` datetime DEFAULT NULL,
              `is_active` tinyint(1) DEFAULT 1,
              PRIMARY KEY (`employee_id`),
              UNIQUE KEY `email_address` (`email_address`),
              KEY `idx_role` (`role`),
              KEY `idx_branch_key` (`branch_key`),
              KEY `idx_is_active` (`is_active`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Employee table created")
        
        # Admin table (legacy)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Admin` (
              `admin_id` int(11) NOT NULL AUTO_INCREMENT,
              `first_name` varchar(100) DEFAULT NULL,
              `last_name` varchar(100) DEFAULT NULL,
              `email_address` varchar(255) NOT NULL,
              `password_hash` varchar(255) NOT NULL,
              `role` varchar(50) NOT NULL,
              `branch_key` varchar(50) DEFAULT NULL,
              `account_created` datetime DEFAULT current_timestamp(),
              PRIMARY KEY (`admin_id`),
              UNIQUE KEY `email_address` (`email_address`),
              KEY `idx_role` (`role`),
              KEY `idx_branch_key` (`branch_key`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Admin table created")
        
        # Users table
        cur.execute("""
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
              UNIQUE KEY `email` (`email`),
              KEY `idx_is_active` (`is_active`),
              KEY `idx_created_at` (`created_at`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Users table created")
        
        # Transactions table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Transactions` (
              `transaction_id` int(11) NOT NULL AUTO_INCREMENT,
              `branch_key` varchar(50) NOT NULL,
              `transaction_type` varchar(50) NOT NULL COMMENT 'rental, sale, deposit, payment',
              `property_id` int(11) DEFAULT NULL,
              `customer_id` int(11) DEFAULT NULL,
              `owner_id` int(11) DEFAULT NULL,
              `amount` decimal(15,2) NOT NULL,
              `currency` varchar(3) DEFAULT 'PHP',
              `transaction_date` datetime NOT NULL,
              `status` varchar(50) DEFAULT 'pending' COMMENT 'pending, completed, cancelled, refunded',
              `payment_method` varchar(50) DEFAULT NULL,
              `reference_number` varchar(100) DEFAULT NULL,
              `notes` text DEFAULT NULL,
              `created_by` int(11) DEFAULT NULL COMMENT 'employee_id',
              `date_created` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`transaction_id`),
              KEY `idx_branch_key` (`branch_key`),
              KEY `idx_transaction_type` (`transaction_type`),
              KEY `idx_property_id` (`property_id`),
              KEY `idx_customer_id` (`customer_id`),
              KEY `idx_owner_id` (`owner_id`),
              KEY `idx_status` (`status`),
              KEY `idx_transaction_date` (`transaction_date`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Transactions table created")
        
        # Events table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Events` (
              `event_id` int(11) NOT NULL AUTO_INCREMENT,
              `branch_key` varchar(50) NOT NULL,
              `event_name` varchar(255) NOT NULL,
              `event_type` varchar(50) DEFAULT NULL COMMENT 'property_viewing, open_house, meeting, training',
              `description` text DEFAULT NULL,
              `event_date` datetime NOT NULL,
              `end_date` datetime DEFAULT NULL,
              `location` varchar(255) DEFAULT NULL,
              `organizer_id` int(11) DEFAULT NULL COMMENT 'employee_id',
              `property_id` int(11) DEFAULT NULL,
              `max_attendees` int(11) DEFAULT NULL,
              `status` varchar(50) DEFAULT 'scheduled' COMMENT 'scheduled, ongoing, completed, cancelled',
              `date_created` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`event_id`),
              KEY `idx_branch_key` (`branch_key`),
              KEY `idx_event_type` (`event_type`),
              KEY `idx_event_date` (`event_date`),
              KEY `idx_status` (`status`),
              KEY `idx_property_id` (`property_id`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Events table created")
        
        conn.commit()
        cur.close()
        conn.close()
        return True
        
    except Error as e:
        print(f"❌ Error creating main tables: {e}")
        return False

def create_branch_tables(branch_key, branch_config):
    """Create all branch database tables."""
    print_header(f"Creating Branch Database Tables: {branch_key}")
    
    try:
        conn = mysql.connector.connect(
            host=branch_config["host"],
            user=branch_config["user"],
            password=branch_config["password"],
            database=branch_config["database"],
            port=branch_config["port"]
        )
        cur = conn.cursor()
        
        # Property table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Property` (
              `property_id` int(11) NOT NULL AUTO_INCREMENT,
              `owner_id` int(11) DEFAULT NULL,
              `title` varchar(255) NOT NULL,
              `description` text DEFAULT NULL,
              `price` decimal(15,2) NOT NULL,
              `listing_type` varchar(50) NOT NULL COMMENT 'sale, rent, lease',
              `property_type` varchar(50) DEFAULT NULL COMMENT 'house, condo, apartment, lot, commercial',
              `bedrooms` int(11) DEFAULT NULL,
              `bathrooms` int(11) DEFAULT NULL,
              `floor_area` decimal(10,2) DEFAULT NULL COMMENT 'in square meters',
              `lot_area` decimal(10,2) DEFAULT NULL COMMENT 'in square meters',
              `barangay` varchar(100) DEFAULT NULL,
              `full_address` text DEFAULT NULL,
              `city` varchar(100) DEFAULT 'Cagayan de Oro',
              `status` varchar(50) DEFAULT 'available' COMMENT 'available, sold, rented, pending, inactive',
              `featured` tinyint(1) DEFAULT 0,
              `date_posted` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`property_id`),
              KEY `idx_owner_id` (`owner_id`),
              KEY `idx_listing_type` (`listing_type`),
              KEY `idx_property_type` (`property_type`),
              KEY `idx_status` (`status`),
              KEY `idx_barangay` (`barangay`),
              KEY `idx_price` (`price`),
              KEY `idx_featured` (`featured`),
              KEY `idx_date_posted` (`date_posted`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Property table created")
        
        # Property_Owner table
        cur.execute("""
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
              PRIMARY KEY (`owner_id`),
              KEY `idx_email_address` (`email_address`),
              KEY `idx_is_active` (`is_active`),
              KEY `idx_date_registered` (`date_registered`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Property_Owner table created")
        
        # Customer table
        cur.execute("""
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
              PRIMARY KEY (`customer_id`),
              KEY `idx_email_address` (`email_address`),
              KEY `idx_is_active` (`is_active`),
              KEY `idx_date_registered` (`date_registered`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Customer table created")
        
        # Appointment table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Appointment` (
              `appointment_id` int(11) NOT NULL AUTO_INCREMENT,
              `property_id` int(11) NOT NULL,
              `customer_id` int(11) NOT NULL,
              `appointment_datetime` datetime NOT NULL,
              `duration_minutes` int(11) DEFAULT 60,
              `status` varchar(50) DEFAULT 'scheduled' COMMENT 'scheduled, confirmed, completed, cancelled, no_show',
              `notes` text DEFAULT NULL,
              `created_by` int(11) DEFAULT NULL COMMENT 'employee_id or customer_id',
              `date_created` datetime DEFAULT current_timestamp(),
              `date_updated` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp(),
              PRIMARY KEY (`appointment_id`),
              KEY `idx_property_id` (`property_id`),
              KEY `idx_customer_id` (`customer_id`),
              KEY `idx_appointment_datetime` (`appointment_datetime`),
              KEY `idx_status` (`status`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Appointment table created")
        
        # Message_Communication table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS `Message_Communication` (
              `message_id` int(11) NOT NULL AUTO_INCREMENT,
              `customer_id` int(11) DEFAULT NULL,
              `owner_id` int(11) DEFAULT NULL,
              `employee_id` int(11) DEFAULT NULL COMMENT 'if message involves staff',
              `property_id` int(11) DEFAULT NULL,
              `message_content` text NOT NULL,
              `sender_type` varchar(50) NOT NULL COMMENT 'customer, owner, employee',
              `receiver_type` varchar(50) NOT NULL COMMENT 'customer, owner, employee',
              `is_read` tinyint(1) DEFAULT 0,
              `timestamp` datetime DEFAULT current_timestamp(),
              PRIMARY KEY (`message_id`),
              KEY `idx_customer_id` (`customer_id`),
              KEY `idx_owner_id` (`owner_id`),
              KEY `idx_employee_id` (`employee_id`),
              KEY `idx_property_id` (`property_id`),
              KEY `idx_sender_type` (`sender_type`),
              KEY `idx_timestamp` (`timestamp`),
              KEY `idx_is_read` (`is_read`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci
        """)
        print("✅ Message_Communication table created")
        
        conn.commit()
        cur.close()
        conn.close()
        return True
        
    except Error as e:
        print(f"❌ Error creating branch tables for '{branch_key}': {e}")
        return False

def main():
    import sys
    sys.stdout.flush()
    
    try:
        print_header("DreamHomeCDO Table Creation")
        sys.stdout.flush()
        
        # Create main database tables
        print("Starting main database table creation...")
        sys.stdout.flush()
        if not create_main_tables():
            print("\n❌ Failed to create main database tables")
            sys.exit(1)
        
        # Create branch database tables
        print("\nStarting branch database table creation...")
        sys.stdout.flush()
        success = True
        for branch_key, branch_config in BRANCH_DBS.items():
            if not create_branch_tables(branch_key, branch_config):
                success = False
        
        if not success:
            print("\n⚠️  Some branch tables failed to create")
        
        print("\n" + "=" * 60)
        print("✅ Table creation complete!")
        print("\nNext steps:")
        print("1. Run: python backend/test_db_connection.py")
        print("2. Run: python backend/setup_admin.py")
        print("=" * 60)
        sys.stdout.flush()
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
