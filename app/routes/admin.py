from flask import Blueprint, render_template, session, redirect, url_for
from datetime import datetime
from app.models.attendance import ATTENDANCE_DATA

admin_bp = Blueprint('admin', __name__)

@admin_bp.route("/admin-dashboard")
def admin_dashboard():
    if "user" not in session or session.get("role") != "Admin":
        return redirect(url_for("auth.login"))
    
    # Get statistics
    total = ATTENDANCE_DATA["total_students"]
    present = ATTENDANCE_DATA["today_present"]
    absent = ATTENDANCE_DATA["today_absent"]
    late = ATTENDANCE_DATA["today_late"]
    notifications = ATTENDANCE_DATA["notifications_sent"]
    
    # Calculate percentages
    present_pct = (present / total * 100)
    absent_pct = (absent / total * 100)
    late_pct = (late / total * 100)
    
    # Chart data for attendance graph
    chart_labels = ["Present", "Absent", "Late"]
    chart_values = [present, absent, late]
    
    current_date = datetime.now().strftime('%B %d, %Y')
    
    return render_template("admin_dashboard.html",
                         total=total, present=present, absent=absent, late=late,
                         notifications=notifications, present_pct=present_pct,
                         absent_pct=absent_pct, late_pct=late_pct,
                         chart_labels=chart_labels, chart_values=chart_values,
                         current_date=current_date)