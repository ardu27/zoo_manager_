from pydantic import BaseModel
from typing import Optional

class UserResponseDTO(BaseModel):
    id: int
    username: str
    email: str
    phone: Optional[str] = None
    role: str

class UserUpdateDTO(BaseModel):
    username: str
    email: str
    phone: Optional[str] = None
    role: str

class LoginDTO(BaseModel):
    username: str
    password: str

class UserCreateDTO(BaseModel):
    username: str
    password: str
    email: str
    phone: Optional[str] = None
    role: str
