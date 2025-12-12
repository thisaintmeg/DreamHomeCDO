# auth_routes.py
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db import get_main_connection

bp = Blueprint("auth", __name__)

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_main_connection()
        cur = conn.cursor(dictionary=True)
        # Try Employee table first (new structure), then Admin (legacy)
        cur.execute("""
            SELECT employee_id as admin_id, first_name, last_name, email_address, password_hash, role, branch_key
            FROM Employee
            WHERE email_address = %s AND is_active = 1
        """, (email,))
        user = cur.fetchone()
        
        # Fallback to Admin table if not found in Employee
        if not user:
            cur.execute("""
                SELECT admin_id, first_name, last_name, email_address, password_hash, role, branch_key
                FROM Admin
                WHERE email_address = %s
            """, (email,))
            user = cur.fetchone()
        
        cur.close()
        conn.close()

        # Validate password using proper hashing
        if not user or not check_password_hash(user["password_hash"], password):
            flash("Invalid email or password", "error")
            return render_template("login.html")

        session.clear()
        session["user_id"] = user["admin_id"]
        session["role"] = user["role"]
        session["branch_key"] = user["branch_key"]
        # Store user name for display
        if user.get("first_name") and user.get("last_name"):
            session["user_name"] = f"{user['first_name']} {user['last_name']}"
        elif user.get("first_name"):
            session["user_name"] = user["first_name"]
        else:
            session["user_name"] = user.get("email_address", "User")

        if user["role"] == "admin":
            return redirect(url_for("admin.dashboard"))
        else:
            return redirect(url_for("branch.dashboard"))

    return render_template("login.html")

@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))

