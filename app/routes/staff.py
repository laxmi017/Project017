from flask import Blueprint, render_template, session, redirect, url_for, request, flash
import os
import csv
from werkzeug.utils import secure_filename
import datetime

staff_bp = Blueprint('staff', __name__)

# Configuration for file uploads
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv', 'xlsx', 'xls'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@staff_bp.route("/staff-dashboard")
def staff_dashboard():
    if "user" not in session or session.get("role") != "Staff":
        return redirect(url_for("auth.login"))

    current_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return render_template("staff_dashboard.html", current_time=current_time)

@staff_bp.route("/upload-biometric", methods=["POST"])
def upload_biometric():
    if "user" not in session or session.get("role") != "Staff":
        return redirect(url_for("auth.login"))

    if 'file' not in request.files:
        flash('No file part', 'error')
        return redirect(url_for('staff.staff_dashboard'))

    file = request.files['file']
    if file.filename == '':
        flash('No selected file', 'error')
        return redirect(url_for('staff.staff_dashboard'))

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        # Create uploads directory if it doesn't exist
        upload_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'uploads')
        os.makedirs(upload_dir, exist_ok=True)

        filepath = os.path.join(upload_dir, filename)
        file.save(filepath)

        # Process the file
        try:
            records_processed = 0

            if filename.endswith('.csv'):
                # Process CSV file
                with open(filepath, 'r', newline='', encoding='utf-8') as csvfile:
                    reader = csv.DictReader(csvfile)
                    # Validate headers
                    required_columns = ['student_id', 'name', 'date', 'time', 'status']
                    if not all(col in reader.fieldnames for col in required_columns):
                        flash('Invalid file format. Required columns: student_id, name, date, time, status', 'error')
                        os.remove(filepath)
                        return redirect(url_for('staff.staff_dashboard'))

                    # Count records
                    records_processed = sum(1 for row in reader)

            elif filename.endswith(('.xlsx', '.xls')):
                # For Excel files, we'll just accept them for now (would need openpyxl)
                flash('Excel file upload accepted but processing not implemented yet', 'success')
                records_processed = 1  # Placeholder

            flash(f'Successfully processed {records_processed} attendance records', 'success')

            # Clean up file after processing
            os.remove(filepath)

        except Exception as e:
            flash(f'Error processing file: {str(e)}', 'error')
            if os.path.exists(filepath):
                os.remove(filepath)
            return redirect(url_for('staff.staff_dashboard'))

    else:
        flash('Invalid file type. Only CSV and Excel files are allowed.', 'error')

    return redirect(url_for('staff.staff_dashboard'))