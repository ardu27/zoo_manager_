from typing import List, Optional
from Infrastructure.UserDAO import UserDAO
from Domain.User import User, UserRole
from Services.NotificationObserver import Subject

class UserService:
    def __init__(self, dao: UserDAO, subject: Subject):
        self.userDAO = dao
        self.subject = subject
        
    def GetAllUsers(self, role: Optional[UserRole] = None) -> List[User]:
        return self.userDAO.GetAll(role)
        
    def GetUserById(self, id: int) -> Optional[User]:
        return self.userDAO.GetById(id)
        
    def CreateUser(self, user: User) -> bool:
        return self.userDAO.Create(user)
        
    def UpdateUser(self, id: int, user_data: User) -> bool:
        success = self.userDAO.Update(id, user_data)
        if success:
            # Trigger Observer Pattern
            updated_user = self.userDAO.GetById(id)
            self.subject.notify(updated_user, "profile_update")
        return success

    def DeleteUser(self, id: int) -> bool:
        return self.userDAO.Delete(id)
