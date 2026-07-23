from typing import List, Optional
from sqlalchemy.orm import Session
from Infrastructure.UserEntity import UserEntity
from Domain.User import User, UserRole

from Domain.DAOContracts.IUserDAO import IUserDAO

class UserDAO(IUserDAO):
    def __init__(self, session: Session):
        self.dbSession = session
        
    def GetAll(self, role: Optional[UserRole] = None) -> List[User]:
        query = self.dbSession.query(UserEntity)
        if role:
            query = query.filter(UserEntity.role == role)
        entities = query.all()
        return [entity.ToUser() for entity in entities]
        
    def GetById(self, id: int) -> Optional[User]:
        entity = self.dbSession.query(UserEntity).filter(UserEntity.id == id).first()
        if entity:
            return entity.ToUser()
        return None
        
    def GetByUsername(self, username: str) -> Optional[User]:
        entity = self.dbSession.query(UserEntity).filter(UserEntity.username == username).first()
        if entity:
            return entity.ToUser()
        return None

    def Create(self, u: User) -> bool:
        try:
            entity = UserEntity(
                username=u.username,
                email=u.email,
                phone=u.phone,
                password_hash=u.password_hash,
                role=u.role
            )
            self.dbSession.add(entity)
            self.dbSession.commit()
            return True
        except Exception as e:
            self.dbSession.rollback()
            return False

    def Update(self, id: int, u: User) -> bool:
        try:
            entity = self.dbSession.query(UserEntity).filter(UserEntity.id == id).first()
            if not entity: return False
            entity.username = u.username
            entity.email = u.email
            entity.phone = u.phone
            entity.role = u.role
            self.dbSession.commit()
            return True
        except Exception:
            self.dbSession.rollback()
            return False

    def Delete(self, id: int) -> bool:
        try:
            entity = self.dbSession.query(UserEntity).filter(UserEntity.id == id).first()
            if not entity: return False
            self.dbSession.delete(entity)
            self.dbSession.commit()
            return True
        except Exception:
            self.dbSession.rollback()
            return False
