# user_routes.py
from flask import Blueprint, render_template, request, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db import get_main_connection, get_branch_connection
from config import BRANCH_DBS

bp = Blueprint("user", __name__, url_prefix="/user")

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        fullname = request.form["fullname"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        hashed = generate_password_hash(password)

        conn = get_main_connection()
        cur = conn.cursor()
        try:
            cur.execute("""
                INSERT INTO Users (fullname, email, password, phone)
                VALUES (%s, %s, %s, %s)
            """, (fullname, email, hashed, phone))
            conn.commit()
        except Exception as e:
            conn.rollback()
            return render_template("user_register.html", error="Registration failed. Email may already exist.")
        finally:
            cur.close()
            conn.close()

        return redirect(url_for("user.login"))

    return render_template("user_register.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_main_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM Users WHERE email=%s AND is_active=1", (email,))
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["user_id"]
            session["user_name"] = user["fullname"]
            return redirect(url_for("user.home"))

        return render_template("user_login.html", error="Invalid login")

    return render_template("user_login.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("user.login"))


@bp.route("/home")
def home():
    if "user_id" not in session:
        return redirect(url_for("user.login"))

    # Properties are in branch databases - query all branches and aggregate
    properties = []
    
    # Query all branch databases
    for branch_key, branch_config in BRANCH_DBS.items():
        try:
            conn = get_branch_connection(branch_key)
            cur = conn.cursor(dictionary=True)
            try:
                # Get properties with status 'available' or 'pending' (visible to users)
                cur.execute("""
                    SELECT property_id, title, barangay, price, listing_type, status, property_type, 
                           bedrooms, bathrooms, floor_area, lot_area, full_address, city, date_posted
                    FROM Property 
                    WHERE status IN ('available', 'pending')
                    ORDER BY COALESCE(date_posted, '1970-01-01 00:00:00') DESC, property_id DESC
                """)
                branch_properties = cur.fetchall()
                # Add branch_key to each property for reference
                for prop in branch_properties:
                    prop['branch_key'] = branch_key
                properties.extend(branch_properties)
            except Exception as e:
                # If Property table doesn't exist or query fails, skip this branch
                pass
            finally:
                cur.close()
                conn.close()
        except Exception as e:
            # If connection fails, skip this branch
            pass
    
    # Also try main DB in case properties are stored there
    try:
        conn = get_main_connection()
        cur = conn.cursor(dictionary=True)
        try:
            cur.execute("""
                SELECT property_id, title, barangay, price, listing_type, status, property_type,
                       bedrooms, bathrooms, floor_area, lot_area, full_address, city, date_posted
                FROM Property 
                WHERE status IN ('available', 'pending')
                ORDER BY COALESCE(date_posted, '1970-01-01 00:00:00') DESC, property_id DESC
            """)
            main_properties = cur.fetchall()
            for prop in main_properties:
                prop['branch_key'] = 'main'
            properties.extend(main_properties)
        except:
            # Property table doesn't exist in main DB, that's okay
            pass
        finally:
            cur.close()
            conn.close()
    except:
        pass

    return render_template("user_home.html", properties=properties, username=session["user_name"])


@bp.route("/property/<int:property_id>")
def property(property_id):
    if "user_id" not in session:
        return redirect(url_for("user.login"))

    prop = None
    
    # Search all branch databases for the property
    for branch_key, branch_config in BRANCH_DBS.items():
        try:
            conn = get_branch_connection(branch_key)
            cur = conn.cursor(dictionary=True)
            try:
                cur.execute("SELECT * FROM Property WHERE property_id=%s", (property_id,))
                prop = cur.fetchone()
                if prop:
                    prop['branch_key'] = branch_key
                    break
            except:
                pass
            finally:
                cur.close()
                conn.close()
        except:
            pass
    
    # If not found in branches, try main DB
    if not prop:
        try:
            conn = get_main_connection()
            cur = conn.cursor(dictionary=True)
            try:
                cur.execute("SELECT * FROM Property WHERE property_id=%s", (property_id,))
                prop = cur.fetchone()
                if prop:
                    prop['branch_key'] = 'main'
            except:
                pass
            finally:
                cur.close()
                conn.close()
        except:
            pass

    if not prop:
        return redirect(url_for("user.home"))

    return render_template("user_property.html", property=prop)


@bp.route("/property/<int:property_id>/book", methods=["POST"])
def book_appointment(property_id):
    if "user_id" not in session:
        return redirect(url_for("user.login"))

    # Get user info from main DB
    conn_main = get_main_connection()
    cur_main = conn_main.cursor(dictionary=True)
    try:
        cur_main.execute("SELECT * FROM Users WHERE user_id=%s", (session["user_id"],))
        user = cur_main.fetchone()
    finally:
        cur_main.close()
        conn_main.close()

    if not user:
        flash("User not found.", "error")
        return redirect(url_for("user.home"))

    # Get property to find which branch it belongs to
    prop = None
    branch_key = None
    
    # Search all branch databases for the property
    for bk, branch_config in BRANCH_DBS.items():
        try:
            conn = get_branch_connection(bk)
            cur = conn.cursor(dictionary=True)
            try:
                cur.execute("SELECT * FROM Property WHERE property_id=%s", (property_id,))
                prop = cur.fetchone()
                if prop:
                    branch_key = bk
                    break
            except:
                pass
            finally:
                cur.close()
                conn.close()
        except:
            pass

    if not prop:
        flash("Property not found.", "error")
        return redirect(url_for("user.home"))

    if prop.get('status') not in ['available', 'pending']:
        flash("This property is not available for viewing.", "error")
        return redirect(url_for("user.property", property_id=property_id))

    # Get or create customer in the branch database
    branch_conn = get_branch_connection(branch_key)
    branch_cur = branch_conn.cursor(dictionary=True)
    
    try:
        # Try to find existing customer by email
        customer_id = None
        if user.get('email'):
            branch_cur.execute("SELECT customer_id FROM Customer WHERE email_address=%s", (user['email'],))
            existing_customer = branch_cur.fetchone()
            if existing_customer:
                customer_id = existing_customer['customer_id']
        
        # If not found, create new customer record
        if not customer_id:
            # Parse fullname into first_name and last_name
            name_parts = user['fullname'].strip().split()
            first_name = name_parts[0] if name_parts else user['fullname']
            last_name = name_parts[-1] if len(name_parts) > 1 else ""
            middle_name = " ".join(name_parts[1:-1]) if len(name_parts) > 2 else None
            
            contact_number = request.form.get('contact_number') or user.get('phone', '')
            
            branch_cur.execute("""
                INSERT INTO Customer (first_name, middle_name, last_name, email_address, contact_number, date_registered)
                VALUES (%s, %s, %s, %s, %s, NOW())
            """, (first_name, middle_name, last_name, user.get('email', ''), contact_number))
            branch_conn.commit()
            customer_id = branch_cur.lastrowid

        # Create appointment
        appointment_datetime = request.form.get('appointment_datetime')
        notes = request.form.get('notes', '')
        
        branch_cur.execute("""
            INSERT INTO Appointment (property_id, customer_id, appointment_datetime, status, notes, created_by, date_created)
            VALUES (%s, %s, %s, 'scheduled', %s, %s, NOW())
        """, (property_id, customer_id, appointment_datetime, notes, customer_id))
        branch_conn.commit()
        
        flash("Appointment booked successfully! We'll contact you to confirm.", "success")
        
    except Exception as e:
        branch_conn.rollback()
        flash(f"Failed to book appointment: {str(e)}", "error")
    finally:
        branch_cur.close()
        branch_conn.close()

    return redirect(url_for("user.property", property_id=property_id))

