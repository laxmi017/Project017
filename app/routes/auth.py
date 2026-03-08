from flask import Blueprint, render_template, request, redirect, session, url_for
import re
from app.models.user import USERS

auth_bp = Blueprint('auth', __name__)

def validate_email_or_username(username):
    """Validate email format or username"""
    if "@" in username:
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, username))
    return len(username) >= 3

def validate_password(password):
    """Validate password (at least 6 characters)"""
    return len(password) >= 6

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        role = request.form.get("role", "").strip()
        
        # Validation
        if not username:
            error = "Username or Email is required"
        elif not password:
            error = "Password is required"
        elif not role:
            error = "Please select a user role"
        elif not validate_email_or_username(username):
            error = "Invalid username or email format"
        elif not validate_password(password):
            error = "Password must be at least 6 characters"
        elif username not in USERS:
            error = "Invalid username or email"
        elif USERS[username]["password"] != password:
            error = "Invalid password"
        elif USERS[username]["role"] != role:
            error = f"This account is for {USERS[username]['role']} role, not {role}"
        else:
            session["user"] = username
            session["role"] = role
            if role.lower() == "admin":
                return redirect(url_for("admin.admin_dashboard"))
            elif role.lower() == "teacher":
                return redirect(url_for("teacher.teacher_dashboard"))
            elif role.lower() == "staff":
                return redirect(url_for("staff.staff_dashboard"))
    
    return render_template("login.html", error=error)

@auth_bp.route("/logout")
def logout():
    session.pop("user", None)
    session.pop("role", None)
    return redirect(url_for("auth.login"))