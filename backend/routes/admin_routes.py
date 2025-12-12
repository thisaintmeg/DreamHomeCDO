# admin_routes.py
from flask import Blueprint, render_template, session, redirect, url_for, request, flash
from werkzeug.security import generate_password_hash
from datetime import datetime
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db import get_main_connection, get_branch_connection
from config import BRANCH_DBS

bp = Blueprint("admin", __name__)

def require_admin():
    return session.get("role") == "admin"

@bp.route("/dashboard")
def dashboard():
    if not require_admin():
        return redirect(url_for("auth.login"))
    conn = get_main_connection()
    cur = conn.cursor(dictionary=True)

    # Count branches
    try:
        cur.execute("SELECT COUNT(*) as count FROM Branch")
        result = cur.fetchone()
        branches_count = result["count"] if result else 0
    except:
        branches_count = 0
    
    # Count employees/admins (active)
    try:
        cur.execute("SELECT COUNT(*) as count FROM Employee WHERE is_active = 1")
        result = cur.fetchone()
        employees_count = result["count"] if result else 0
    except:
        try:
            cur.execute("SELECT COUNT(*) as count FROM Admin")
            result = cur.fetchone()
            employees_count = result["count"] if result else 0
        except:
            employees_count = 0
    
    # Count public users (customers)
    try:
        cur.execute("SELECT COUNT(*) as count FROM Users WHERE is_active = 1")
        result = cur.fetchone()
        public_users_count = result["count"] if result else 0
    except:
        public_users_count = 0
    
    # Get all branches - use exact same query as branches page
    cur.execute("SELECT * FROM Branch")
    recent_branches = cur.fetchall() or []
    
    # Get all employees - use exact same query as users page
    try:
        cur.execute("SELECT employee_id as admin_id, first_name, last_name, email_address, role, branch_key, account_created FROM Employee WHERE is_active = 1")
        recent_employees = cur.fetchall() or []
    except:
        try:
            cur.execute("SELECT * FROM Admin")
            recent_employees = cur.fetchall() or []
        except:
            recent_employees = []

    # Count appointments from all branch databases
    appointments_count = 0
    all_appointments = []
    
    for branch_key, branch_config in BRANCH_DBS.items():
        try:
            branch_conn = get_branch_connection(branch_key)
            branch_cur = branch_conn.cursor(dictionary=True)
            try:
                # Count appointments
                branch_cur.execute("SELECT COUNT(*) as count FROM Appointment")
                result = branch_cur.fetchone()
                if result:
                    appointments_count += result["count"]
                
                # Get recent appointments with property and customer info
                branch_cur.execute("""
                    SELECT a.appointment_id, a.property_id, a.customer_id, 
                           a.appointment_datetime, a.status, a.date_created,
                           p.title AS property_title,
                           CONCAT(c.first_name, ' ', c.last_name) AS customer_name
                    FROM Appointment a
                    LEFT JOIN Property p ON a.property_id = p.property_id
                    LEFT JOIN Customer c ON a.customer_id = c.customer_id
                    ORDER BY COALESCE(a.date_created, a.appointment_datetime, '1970-01-01 00:00:00') DESC, a.appointment_id DESC
                """)
                branch_appointments = branch_cur.fetchall() or []
                for apt in branch_appointments:
                    apt['branch_key'] = branch_key
                all_appointments.extend(branch_appointments)
            except:
                pass
            finally:
                branch_cur.close()
                branch_conn.close()
        except:
            pass
    
    # Get top 5 most recent appointments
    recent_appointments = sorted(
        all_appointments,
        key=lambda x: (
            x.get('date_created') if x.get('date_created') else 
            (x.get('appointment_datetime') if x.get('appointment_datetime') else datetime.min),
            x.get('appointment_id', 0)
        ),
        reverse=True
    )[:5]

    cur.close()
    conn.close()
    return render_template("admin_dashboard.html",
                           branches_count=branches_count,
                           employees_count=employees_count,
                           public_users_count=public_users_count,
                           appointments_count=appointments_count,
                           recent_branches=recent_branches,
                           recent_employees=recent_employees,
                           recent_appointments=recent_appointments)

@bp.route("/branches", methods=["GET", "POST"])
def branches():
    if not require_admin():
        return redirect(url_for("auth.login"))
    conn = get_main_connection()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        branch_key = request.form["branch_key"]
        branch_name = request.form["branch_name"]
        street = request.form["street"]
        barangay = request.form["barangay"]
        contact_number = request.form["contact_number"]
        cur2 = conn.cursor()
        cur2.execute("""
            INSERT INTO Branch (branch_key, branch_name, street, barangay, contact_number, date_created)
            VALUES (%s,%s,%s,%s,%s,NOW())
        """, (branch_key, branch_name, street, barangay, contact_number))
        conn.commit()
        cur2.close()
        flash("Branch added.", "success")

    cur.execute("SELECT * FROM Branch")
    branches = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("branches.html", branches=branches)

@bp.route("/users", methods=["GET", "POST"])
def users():
    if not require_admin():
        return redirect(url_for("auth.login"))
    conn = get_main_connection()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email_address"]
        password = request.form["password"]
        role = request.form["role"]
        branch_key = request.form.get("branch_key") or None

        # Hash password before storing
        password_hash = generate_password_hash(password)
        
        cur2 = conn.cursor()
        # Try Employee table first (new structure), fallback to Admin (legacy)
        try:
            cur2.execute("""
                INSERT INTO Employee (first_name, last_name, email_address, password_hash, role, branch_key, account_created)
                VALUES (%s, %s, %s, %s, %s, %s, NOW())
            """, (first_name, last_name, email, password_hash, role, branch_key))
        except:
            # Fallback to Admin table for backward compatibility
            cur2.execute("""
                INSERT INTO Admin (first_name, last_name, email_address, password_hash, role, branch_key, account_created)
                VALUES (%s, %s, %s, %s, %s, %s, NOW())
            """, (first_name, last_name, email, password_hash, role, branch_key))
        conn.commit()
        cur2.close()
        flash("User added.", "success")

    # Fetch from Employee table (new), fallback to Admin (legacy)
    try:
        cur.execute("SELECT employee_id as admin_id, first_name, last_name, email_address, role, branch_key, account_created FROM Employee WHERE is_active = 1")
        users = cur.fetchall()
    except:
        cur.execute("SELECT * FROM Admin")
        users = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("users.html", users=users)

@bp.route("/appointments")
def appointments():
    if not require_admin():
        return redirect(url_for("auth.login"))
    
    all_appointments = []
    
    # Query appointments from all branch databases
    for branch_key, branch_config in BRANCH_DBS.items():
        try:
            branch_conn = get_branch_connection(branch_key)
            branch_cur = branch_conn.cursor(dictionary=True)
            try:
                branch_cur.execute("""
                    SELECT a.appointment_id, a.property_id, a.customer_id, 
                           a.appointment_datetime, a.status, a.date_created, a.notes,
                           p.title AS property_title, p.barangay AS property_barangay,
                           CONCAT(COALESCE(c.first_name, ''), ' ', 
                                  COALESCE(c.middle_name, ''), ' ', 
                                  COALESCE(c.last_name, '')) AS customer_name,
                           c.contact_number AS customer_contact
                    FROM Appointment a
                    LEFT JOIN Property p ON a.property_id = p.property_id
                    LEFT JOIN Customer c ON a.customer_id = c.customer_id
                    ORDER BY COALESCE(a.date_created, a.appointment_datetime, '1970-01-01 00:00:00') DESC, a.appointment_id DESC
                """)
                branch_appointments = branch_cur.fetchall() or []
                for apt in branch_appointments:
                    apt['branch_key'] = branch_key
                all_appointments.extend(branch_appointments)
            except:
                pass
            finally:
                branch_cur.close()
                branch_conn.close()
        except:
            pass
    
    # Sort all appointments by date
    all_appointments = sorted(
        all_appointments,
        key=lambda x: (
            x.get('date_created') if x.get('date_created') else 
            (x.get('appointment_datetime') if x.get('appointment_datetime') else datetime.min),
            x.get('appointment_id', 0)
        ),
        reverse=True
    )
    
    return render_template("admin_appointments.html", appointments=all_appointments)
