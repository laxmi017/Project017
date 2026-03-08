<<<<<<< HEAD
# Smart College Attendance & Guardian Notification System

A Flask-based web application for managing college attendance and sending notifications to guardians.

## Project Structure

```
project/
├── app/                    # Main application package
│   ├── __init__.py        # Application factory
│   ├── models/            # Data models
│   │   ├── __init__.py
│   │   ├── user.py        # User data and authentication
│   │   └── attendance.py  # Attendance data
│   ├── routes/            # Route blueprints
│   │   ├── __init__.py
│   │   ├── auth.py        # Authentication routes (login/logout)
│   │   ├── admin.py       # Admin dashboard routes
│   │   ├── teacher.py     # Teacher dashboard routes
│   │   └── staff.py       # Staff dashboard routes
│   ├── templates/         # Jinja2 templates
│   │   ├── login.html
│   │   ├── admin_dashboard.html
│   │   ├── teacher_dashboard.html
│   │   └── staff_dashboard.html
│   └── static/            # Static files (CSS, JS, images)
├── config.py              # Configuration settings
├── app.py                 # Application entry point
├── requirements.txt       # Dependencies
└── README.md
```

## Features

- **User Authentication**: Login system with role-based access (Admin/Teacher/Staff)
- **Admin Dashboard**: Overview of attendance statistics, charts, and quick access tools
- **Teacher Dashboard**: Class-wise attendance summaries and student management
- **Staff Dashboard**: Biometric data upload and attendance import functionality
- **File Upload**: Support for CSV and Excel file uploads with validation
- **Responsive Design**: Modern UI with CSS Grid and Flexbox

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   ```bash
   # Windows
   .venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install flask
   ```

## Running the Application

```bash
python app.py
```

The application will be available at `http://127.0.0.1:5000`

## Testing File Upload

A sample CSV file `sample_attendance.csv` is included in the project root for testing the Staff dashboard file upload functionality.

## Demo Credentials

### Admin
- Username: `admin` | Password: `password123`
- Email: `admin@college.edu` | Password: `password123`

### Teacher
- Username: `teacher1` | Password: `teacher123`
- Email: `teacher@college.edu` | Password: `teacher123`

### Staff
- Username: `staff1` | Password: `staff123`
- Email: `staff@college.edu` | Password: `staff123`

## Architecture

The application follows a modular Flask architecture:

- **Blueprints**: Routes are organized into blueprints for better code organization
- **Templates**: HTML templates use Jinja2 templating
- **Models**: Data is separated into model files
- **Configuration**: Settings are centralized in `config.py`

## Technologies Used

- **Flask**: Web framework
- **Jinja2**: Template engine
- **Chart.js**: Data visualization
- **CSS Grid/Flexbox**: Responsive layout
- **Python**: Backend logic
=======
# Project-
This will be the introductory project in python 
>>>>>>> d14bed8e493645d83e67474efcd8a36fa27ce561
