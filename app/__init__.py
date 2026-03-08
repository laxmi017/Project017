from flask import Flask, redirect, url_for, session
from config import Config
from app.models import db, init_db

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize database (dummy for now)
    db.init_app(app)

    # Initialize database tables and default data (dummy for now)
    init_db(app)

    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.admin import admin_bp
    from app.routes.teacher import teacher_bp
    from app.routes.staff import staff_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(teacher_bp)
    app.register_blueprint(staff_bp)

    @app.route("/")
    def home():
        if "user" in session:
            role = session.get("role", "").lower()
            if role == "admin":
                return redirect(url_for("admin.admin_dashboard"))
            elif role == "teacher":
                return redirect(url_for("teacher.teacher_dashboard"))
            elif role == "staff":
                return redirect(url_for("staff.staff_dashboard"))
        return redirect(url_for("auth.login"))

    return app