# User model
USERS = {
    "admin": {"password": "password123", "role": "Admin"},
    "teacher1": {"password": "teacher123", "role": "Teacher"},
    "staff1": {"password": "staff123", "role": "Staff"},
    "admin@college.edu": {"password": "password123", "role": "Admin"},
    "teacher@college.edu": {"password": "teacher123", "role": "Teacher"},
    "staff@college.edu": {"password": "staff123", "role": "Staff"}
}

TEACHER_CLASSES = {
    "teacher1": ["Class A", "Class B"],
    "teacher@college.edu": ["Class A", "Class B"]
}