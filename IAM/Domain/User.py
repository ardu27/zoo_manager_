from enum import Enum

class UserRole(str, Enum):
    VISITOR = "visitor"
    EMPLOYEE = "employee"
    MANAGER = "manager"
    ADMIN = "admin"

class User:
    def __init__(self, id: int, username: str, email: str, role: UserRole, password_hash: str, phone: str = None):
        self.id = id
        self.username = username
        self.email = email
        self.role = role
        self.password_hash = password_hash
        self.phone = phone
