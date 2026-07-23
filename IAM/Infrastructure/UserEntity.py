from sqlalchemy import Column, Integer, String, Enum as SQLEnum
from Infrastructure.database import Base
from Domain.User import User, UserRole

class UserEntity(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    phone = Column("phone_number", String(20), nullable=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(SQLEnum(UserRole), default=UserRole.VISITOR)
    
    def ToUser(self) -> User:
        return User(
            id=self.id,
            username=self.username,
            email=self.email,
            role=self.role,
            password_hash=self.password_hash,
            phone=self.phone
        )
