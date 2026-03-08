from flask import Blueprint, render_template, session, redirect, url_for
from app.models.attendance import ATTENDANCE_DATA
from app.models.user import TEACHER_CLASSES

teacher_bp = Blueprint('teacher', __name__)

@teacher_bp.route("/teacher-dashboard")
def teacher_dashboard():
    if "user" not in session or session.get("role") != "Teacher":
        return redirect(url_for("auth.login"))
    
    username = session["user"]
    classes = TEACHER_CLASSES.get(username, [])
    
    if not classes:
        classes = ["Class A"]  # Default
    
    # Generate class summary HTML
    class_summary_html = ""
    for class_name in classes:
        if class_name in ATTENDANCE_DATA["classes"]:
            data = ATTENDANCE_DATA["classes"][class_name]
            total = data["total"]
            present = data["present"]
            absent = data["absent"]
            attendance_pct = (present / total * 100) if total > 0 else 0
            
            class_summary_html += f"""
            <div class="class-card">
                <h4>{class_name}</h4>
                <div class="class-stats">
                    <div class="class-stat">
                        <span class="stat-label">Total</span>
                        <span class="stat-value">{total}</span>
                    </div>
                    <div class="class-stat">
                        <span class="stat-label">Present</span>
                        <span class="stat-value" style="color: #28a745;">{present}</span>
                    </div>
                    <div class="class-stat">
                        <span class="stat-label">Absent</span>
                        <span class="stat-value" style="color: #dc3545;">{absent}</span>
                    </div>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {attendance_pct}%;"></div>
                </div>
                <div class="progress-text">{attendance_pct:.1f}% Attendance</div>
            </div>
            """
    
    # Sample attendance list for today
    sample_students = [
        {"id": "S001", "name": "John Doe", "class": classes[0], "status": "Present"},
        {"id": "S002", "name": "Jane Smith", "class": classes[0], "status": "Present"},
        {"id": "S003", "name": "Mike Johnson", "class": classes[0], "status": "Absent"},
        {"id": "S004", "name": "Sarah Williams", "class": classes[0], "status": "Late"},
        {"id": "S005", "name": "Tom Brown", "class": classes[1] if len(classes) > 1 else classes[0], "status": "Present"},
    ]
    
    return render_template("teacher_dashboard.html",
                         classes=classes, class_summary_html=class_summary_html,
                         sample_students=sample_students)