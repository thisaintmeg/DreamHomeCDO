from flask import Flask, redirect, url_for, session
from datetime import timedelta
import os
import sys

# Add backend directory to path
backend_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, backend_dir)

import config
from routes import auth_routes, branch_routes, admin_routes, user_routes

# Initialize Flask app with custom template and static folders
app = Flask(__name__,
            template_folder='templates',
            static_folder='static',
            static_url_path='/static')

app.secret_key = config.SECRET_KEY
app.config['DEBUG'] = config.DEBUG
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = not config.DEBUG  # HTTPS only in production
app.permanent_session_lifetime = timedelta(hours=config.SESSION_LIFETIME_HOURS)

# Register blueprints
app.register_blueprint(auth_routes.bp, url_prefix="/")
app.register_blueprint(branch_routes.bp, url_prefix="/branch")
app.register_blueprint(admin_routes.bp, url_prefix="/admin")
app.register_blueprint(user_routes.bp)


# HOME ROUTE
@app.route("/")
def home():
    role = session.get("role")
    if role == "admin":
        return redirect(url_for("admin.dashboard"))
    elif role in ("manager", "staff"):
        return redirect(url_for("branch.dashboard"))
    elif "user_id" in session:
        return redirect(url_for("user.home"))
    return redirect(url_for("auth.login"))



# END PROGRAM
if __name__ == "__main__":
    app.run(debug=config.DEBUG, host='0.0.0.0', port=5000)
