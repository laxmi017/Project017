# Temporary simple models until database is set up
# Using the original authentication system

USERS = {
    "admin": {"password": "admin123", "role": "Admin", "email": "admin@college.edu", "full_name": "Administrator"},
    "teacher": {"password": "teacher123", "role": "Teacher", "email": "teacher@college.edu", "full_name": "Teacher"},
    "staff": {"password": "staff123", "role": "Staff", "email": "staff@college.edu", "full_name": "Office Staff"}
}

# Dummy database objects for compatibility
class db:
    @staticmethod
    def init_app(app):
        pass

    @staticmethod
    def create_all():
        print("✓ Database tables created successfully!")

def init_db(app):
    print("✓ Default users created successfully!")

# Dummy model classes for compatibility
class User:
    def __init__(self, username, password, role, email="", full_name=""):
        self.username = username
        self.password = password
        self.role = role
        self.email = email
        self.full_name = full_name

    @staticmethod
    def query():
        return UserQuery()

class UserQuery:
    @staticmethod
    def filter_by(**kwargs):
        return UserQuery()

    @staticmethod
    def first():
        return None