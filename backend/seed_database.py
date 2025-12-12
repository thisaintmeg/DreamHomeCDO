#!/usr/bin/env python3
"""
Database Seeding Script
Populates databases with realistic sample data for DreamHomeCDO.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import mysql.connector
from mysql.connector import Error
from werkzeug.security import generate_password_hash
from config import MAIN_DB, BRANCH_DBS
from datetime import datetime, timedelta
import random

def print_header(title):
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def seed_main_database():
    """Seed main database with sample data."""
    print_header("Seeding Main Database")
    
    try:
        conn = mysql.connector.connect(
            host=MAIN_DB["host"],
            user=MAIN_DB["user"],
            password=MAIN_DB["password"],
            database=MAIN_DB["database"],
            port=MAIN_DB["port"]
        )
        cur = conn.cursor()
        
        # Seed Branch table
        print("Seeding Branch table...")
        branches = [
            ('main', 'Main Office', 'Velez Street', 'Downtown', 'Cagayan de Oro', '+63-88-857-1234', 'main@dreamhomecdo.com'),
            ('pueblo', 'Pueblo Branch', 'Pueblo Drive', 'Pueblo', 'Cagayan de Oro', '+63-88-857-2345', 'pueblo@dreamhomecdo.com'),
            ('lapasan', 'Lapasan Branch', 'Lapasan Highway', 'Lapasan', 'Cagayan de Oro', '+63-88-857-3456', 'lapasan@dreamhomecdo.com'),
        ]
        
        for branch in branches:
            cur.execute("""
                INSERT INTO Branch (branch_key, branch_name, street, barangay, city, contact_number, email, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, %s, 1)
                ON DUPLICATE KEY UPDATE branch_name=VALUES(branch_name), street=VALUES(street)
            """, branch)
        print(f"✅ Inserted {len(branches)} branches")
        
        # Seed Employee table
        print("Seeding Employee table...")
        employees = [
            ('Super', 'Admin', None, 'admin@dreamhomecdo.com', 'admin123', 'admin', 'main', '+63-917-123-4567'),
            ('Maria', 'Santos', 'Cruz', 'maria.santos@dreamhomecdo.com', 'manager123', 'manager', 'pueblo', '+63-917-234-5678'),
            ('Juan', 'Dela Cruz', 'Reyes', 'juan.delacruz@dreamhomecdo.com', 'staff123', 'staff', 'pueblo', '+63-917-345-6789'),
            ('Ana', 'Garcia', 'Lopez', 'ana.garcia@dreamhomecdo.com', 'manager123', 'manager', 'lapasan', '+63-917-456-7890'),
            ('Carlos', 'Rodriguez', 'Martinez', 'carlos.rodriguez@dreamhomecdo.com', 'staff123', 'staff', 'lapasan', '+63-917-567-8901'),
        ]
        
        for emp in employees:
            password_hash = generate_password_hash(emp[4])
            cur.execute("""
                INSERT INTO Employee (first_name, last_name, middle_name, email_address, password_hash, role, branch_key, phone, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 1)
                ON DUPLICATE KEY UPDATE password_hash=VALUES(password_hash)
            """, (emp[0], emp[1], emp[2], emp[3], password_hash, emp[5], emp[6], emp[7]))
        print(f"✅ Inserted {len(employees)} employees")
        
        # Seed Users table (public users)
        print("Seeding Users table...")
        
        # Check and add is_active column if missing
        cur.execute("SHOW COLUMNS FROM Users LIKE 'is_active'")
        if cur.fetchone() is None:
            print("Adding missing 'is_active' column to Users table...")
            cur.execute("ALTER TABLE Users ADD COLUMN is_active tinyint(1) DEFAULT 1")
            conn.commit()
        
        users = [
            ('John Michael Smith', 'john.smith@email.com', '+63-917-111-1111', 'user123'),
            ('Sarah Jane Johnson', 'sarah.johnson@email.com', '+63-917-222-2222', 'user123'),
            ('Robert James Williams', 'robert.williams@email.com', '+63-917-333-3333', 'user123'),
            ('Emily Rose Brown', 'emily.brown@email.com', '+63-917-444-4444', 'user123'),
            ('Michael David Jones', 'michael.jones@email.com', '+63-917-555-5555', 'user123'),
        ]
        
        for user in users:
            password_hash = generate_password_hash(user[3])
            cur.execute("""
                INSERT INTO Users (fullname, email, phone, password, is_active)
                VALUES (%s, %s, %s, %s, 1)
                ON DUPLICATE KEY UPDATE fullname=VALUES(fullname)
            """, (user[0], user[1], user[2], password_hash))
        print(f"✅ Inserted {len(users)} public users")
        
        # Seed Transactions table
        print("Seeding Transactions table...")
        transaction_types = ['rental', 'sale', 'deposit', 'payment']
        statuses = ['pending', 'completed', 'cancelled']
        payment_methods = ['cash', 'bank_transfer', 'check', 'credit_card']
        
        for i in range(15):
            trans_date = datetime.now() - timedelta(days=random.randint(1, 90))
            branch_key = random.choice(['pueblo', 'lapasan'])
            trans_type = random.choice(transaction_types)
            amount = round(random.uniform(5000, 500000), 2)
            status = random.choice(statuses)
            payment_method = random.choice(payment_methods) if status == 'completed' else None
            
            cur.execute("""
                INSERT INTO Transactions 
                (branch_key, transaction_type, property_id, customer_id, owner_id, amount, currency, 
                 transaction_date, status, payment_method, reference_number, created_by, date_created)
                VALUES (%s, %s, %s, %s, %s, %s, 'PHP', %s, %s, %s, %s, %s, NOW())
            """, (
                branch_key, trans_type,
                random.randint(1, 10) if random.choice([True, False]) else None,
                random.randint(1, 5) if random.choice([True, False]) else None,
                random.randint(1, 5) if random.choice([True, False]) else None,
                amount, trans_date, status, payment_method,
                f'REF-{random.randint(10000, 99999)}' if status == 'completed' else None,
                random.randint(2, 5)  # employee_id
            ))
        print("✅ Inserted 15 transactions")
        
        # Seed Events table
        print("Seeding Events table...")
        event_types = ['property_viewing', 'open_house', 'meeting', 'training']
        event_statuses = ['scheduled', 'ongoing', 'completed', 'cancelled']
        
        for i in range(10):
            event_date = datetime.now() + timedelta(days=random.randint(1, 30))
            end_date = event_date + timedelta(hours=random.randint(1, 4))
            branch_key = random.choice(['pueblo', 'lapasan'])
            event_type = random.choice(event_types)
            status = random.choice(event_statuses)
            
            cur.execute("""
                INSERT INTO Events 
                (branch_key, event_name, event_type, description, event_date, end_date, location, 
                 organizer_id, property_id, max_attendees, status, date_created)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
            """, (
                branch_key,
                f'{event_type.replace("_", " ").title()} Event',
                event_type,
                f'Sample {event_type} event description',
                event_date,
                end_date,
                f'{branch_key.title()} Branch Office',
                random.randint(2, 5),  # organizer_id
                random.randint(1, 10) if event_type == 'property_viewing' else None,
                random.randint(10, 50),
                status
            ))
        print("✅ Inserted 10 events")
        
        conn.commit()
        cur.close()
        conn.close()
        print("\n✅ Main database seeded successfully!")
        return True
        
    except Error as e:
        print(f"❌ Error seeding main database: {e}")
        import traceback
        traceback.print_exc()
        return False

def seed_branch_database(branch_key, branch_config):
    """Seed a branch database with sample data."""
    print_header(f"Seeding Branch Database: {branch_key}")
    
    try:
        conn = mysql.connector.connect(
            host=branch_config["host"],
            user=branch_config["user"],
            password=branch_config["password"],
            database=branch_config["database"],
            port=branch_config["port"]
        )
        cur = conn.cursor()
        
        # Seed Property_Owner table
        print("Seeding Property_Owner table...")
        owners = [
            ('Roberto', 'Santos', 'Cruz', '+63-917-601-1111', 'roberto.santos@email.com', 'Carmen', '123 Carmen Street, Carmen', 'Cagayan de Oro'),
            ('Maria', 'Gonzales', 'Reyes', '+63-917-602-2222', 'maria.gonzales@email.com', 'Macasandig', '456 Macasandig Avenue', 'Cagayan de Oro'),
            ('Jose', 'Fernandez', 'Lopez', '+63-917-603-3333', 'jose.fernandez@email.com', 'Lapasan', '789 Lapasan Road', 'Cagayan de Oro'),
            ('Carmen', 'Torres', 'Martinez', '+63-917-604-4444', 'carmen.torres@email.com', 'Pueblo', '321 Pueblo Drive', 'Cagayan de Oro'),
            ('Pedro', 'Ramos', 'Diaz', '+63-917-605-5555', 'pedro.ramos@email.com', 'Gusa', '654 Gusa Boulevard', 'Cagayan de Oro'),
        ]
        
        for owner in owners:
            cur.execute("""
                INSERT INTO Property_Owner 
                (first_name, middle_name, last_name, contact_number, email_address, barangay, full_address, city, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 1)
                ON DUPLICATE KEY UPDATE first_name=VALUES(first_name)
            """, owner)
        print(f"✅ Inserted {len(owners)} property owners")
        
        # Seed Customer table
        print("Seeding Customer table...")
        customers = [
            ('Jennifer', 'Ann', 'Lee', '+63-917-701-1111', 'jennifer.lee@email.com', 'Carmen', '111 Carmen Street', 'Cagayan de Oro'),
            ('Mark', 'Anthony', 'Tan', '+63-917-702-2222', 'mark.tan@email.com', 'Macasandig', '222 Macasandig Avenue', 'Cagayan de Oro'),
            ('Lisa', 'Marie', 'Chua', '+63-917-703-3333', 'lisa.chua@email.com', 'Lapasan', '333 Lapasan Road', 'Cagayan de Oro'),
            ('James', 'Patrick', 'Ong', '+63-917-704-4444', 'james.ong@email.com', 'Pueblo', '444 Pueblo Drive', 'Cagayan de Oro'),
            ('Michelle', 'Grace', 'Lim', '+63-917-705-5555', 'michelle.lim@email.com', 'Gusa', '555 Gusa Boulevard', 'Cagayan de Oro'),
        ]
        
        for customer in customers:
            cur.execute("""
                INSERT INTO Customer 
                (first_name, middle_name, last_name, contact_number, email_address, barangay, full_address, city, is_active)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 1)
                ON DUPLICATE KEY UPDATE first_name=VALUES(first_name)
            """, customer)
        print(f"✅ Inserted {len(customers)} customers")
        
        # Seed Property table
        print("Seeding Property table...")
        property_types = ['house', 'condo', 'apartment', 'lot', 'commercial']
        listing_types = ['sale', 'rent', 'lease']
        statuses = ['available', 'sold', 'rented', 'pending', 'inactive']
        barangays = ['Carmen', 'Macasandig', 'Lapasan', 'Pueblo', 'Gusa', 'Kauswagan', 'Bulua', 'Nazareth']
        
        properties = []
        for i in range(15):
            owner_id = random.randint(1, 5)
            property_type = random.choice(property_types)
            listing_type = random.choice(listing_types)
            status = random.choice(statuses)
            barangay = random.choice(barangays)
            
            # Price based on type and listing type
            if listing_type == 'sale':
                base_price = random.uniform(500000, 5000000)
            elif listing_type == 'rent':
                base_price = random.uniform(5000, 50000)
            else:  # lease
                base_price = random.uniform(10000, 100000)
            
            bedrooms = random.randint(1, 5) if property_type in ['house', 'condo', 'apartment'] else None
            bathrooms = random.randint(1, 4) if property_type in ['house', 'condo', 'apartment'] else None
            floor_area = round(random.uniform(30, 300), 2) if property_type != 'lot' else None
            lot_area = round(random.uniform(50, 500), 2)
            
            title = f"{property_type.title()} in {barangay}"
            description = f"Beautiful {property_type} located in {barangay}. "
            if bedrooms:
                description += f"{bedrooms} bedroom(s), {bathrooms} bathroom(s). "
            description += f"Floor area: {floor_area} sqm, Lot area: {lot_area} sqm."
            
            full_address = f"{random.randint(100, 999)} {barangay} Street, {barangay}, Cagayan de Oro"
            
            properties.append((
                owner_id, title, description, round(base_price, 2), listing_type, property_type,
                bedrooms, bathrooms, floor_area, lot_area, barangay, full_address, status
            ))
        
        for prop in properties:
            cur.execute("""
                INSERT INTO Property 
                (owner_id, title, description, price, listing_type, property_type, bedrooms, bathrooms, 
                 floor_area, lot_area, barangay, full_address, city, status, featured, date_posted)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 'Cagayan de Oro', %s, %s, NOW())
            """, prop + (random.choice([0, 1]),))  # featured
        print(f"✅ Inserted {len(properties)} properties")
        
        # Seed Appointment table
        print("Seeding Appointment table...")
        appointment_statuses = ['scheduled', 'confirmed', 'completed', 'cancelled', 'no_show']
        
        for i in range(12):
            property_id = random.randint(1, 15)
            customer_id = random.randint(1, 5)
            appointment_date = datetime.now() + timedelta(days=random.randint(-7, 30))
            status = random.choice(appointment_statuses)
            duration = random.choice([30, 60, 90, 120])
            
            cur.execute("""
                INSERT INTO Appointment 
                (property_id, customer_id, appointment_datetime, duration_minutes, status, created_by, date_created)
                VALUES (%s, %s, %s, %s, %s, %s, NOW())
            """, (
                property_id, customer_id, appointment_date, duration, status,
                random.choice([customer_id, random.randint(2, 5)])  # created_by
            ))
        print("✅ Inserted 12 appointments")
        
        # Seed Message_Communication table
        print("Seeding Message_Communication table...")
        sender_types = ['customer', 'owner', 'employee']
        receiver_types = ['customer', 'owner', 'employee']
        
        messages = [
            ('Hello, I am interested in viewing this property. When is it available?', 'customer', 'employee', 1, None, 1, 1),
            ('The property is available for viewing this weekend. Would Saturday 2PM work for you?', 'employee', 'customer', None, 1, 1, 1),
            ('Yes, Saturday 2PM works perfectly. Thank you!', 'customer', 'employee', 1, None, 1, 1),
            ('I have a question about the property price. Is it negotiable?', 'customer', 'owner', 2, 1, 2, 1),
            ('Yes, the price is negotiable. We can discuss it during the viewing.', 'owner', 'customer', None, 2, 1, 2),
            ('What are the payment terms for this property?', 'customer', 'employee', 3, None, 3, 1),
            ('We offer flexible payment plans. Let me send you the details.', 'employee', 'customer', None, 3, 1, 3),
        ]
        
        for msg in messages:
            cur.execute("""
                INSERT INTO Message_Communication 
                (customer_id, owner_id, employee_id, property_id, message_content, sender_type, receiver_type, is_read, timestamp)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, NOW())
            """, (
                msg[2] if msg[1] == 'customer' else (msg[3] if msg[1] == 'owner' else None),
                msg[3] if msg[1] == 'owner' else (msg[2] if msg[1] == 'customer' else None),
                msg[4] if msg[1] == 'employee' else None,
                msg[5],
                msg[0],
                msg[1],
                msg[6],
                random.choice([0, 1])  # is_read
            ))
        print(f"✅ Inserted {len(messages)} messages")
        
        conn.commit()
        cur.close()
        conn.close()
        print(f"\n✅ Branch database '{branch_key}' seeded successfully!")
        return True
        
    except Error as e:
        print(f"❌ Error seeding branch database '{branch_key}': {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    import sys
    
    print_header("DreamHomeCDO Database Seeding")
    sys.stdout.flush()
    
    print("This script will populate the databases with realistic sample data.")
    print("Existing data will be updated where duplicates exist.")
    sys.stdout.flush()
    
    # Check if running non-interactively (for automation)
    if len(sys.argv) > 1 and sys.argv[1] == '--yes':
        response = 'y'
    else:
        try:
            response = input("\nContinue? (y/n): ").lower().strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSeeding cancelled.")
            return
    
    if response != 'y':
        print("Seeding cancelled.")
        return
    
    # Seed main database
    if not seed_main_database():
        print("\n❌ Failed to seed main database")
        return
    
    # Seed branch databases
    success = True
    for branch_key, branch_config in BRANCH_DBS.items():
        if not seed_branch_database(branch_key, branch_config):
            success = False
    
    if not success:
        print("\n⚠️  Some branch databases failed to seed")
    
    print("\n" + "=" * 60)
    print("✅ Database seeding complete!")
    print("\nSample login credentials:")
    print("  Admin: admin@dreamhomecdo.com / admin123")
    print("  Manager: maria.santos@dreamhomecdo.com / manager123")
    print("  Staff: juan.delacruz@dreamhomecdo.com / staff123")
    print("  User: john.smith@email.com / user123")
    print("=" * 60)

if __name__ == "__main__":
    main()
