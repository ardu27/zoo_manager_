from fastapi import APIRouter, Depends, HTTPException, Response
from typing import List, Optional
from sqlalchemy.orm import Session
from Infrastructure.database import get_db
from Infrastructure.UserDAO import UserDAO
from Services.UserService import UserService
from Services.NotificationObserver import Subject, NotificationServiceObserver
from Domain.User import User, UserRole
from Domain.DTOs import UserResponseDTO, UserUpdateDTO, LoginDTO, UserCreateDTO
from Infrastructure.UserEntity import UserEntity
import io
import csv

router = APIRouter(prefix="/users", tags=["Users"])

# DI
def get_user_service(db: Session = Depends(get_db)) -> UserService:
    dao = UserDAO(db)
    subject = Subject()
    subject.attach(NotificationServiceObserver())
    return UserService(dao, subject)

@router.get("", response_model=List[UserResponseDTO])
def GetUsers(role: Optional[UserRole] = None, service: UserService = Depends(get_user_service)):
    users = service.GetAllUsers(role)
    return [UserResponseDTO(id=u.id, username=u.username, email=u.email, phone=u.phone, role=u.role) for u in users]

@router.put("/{user_id}", response_model=bool)
def UpdateUser(user_id: int, u: UserUpdateDTO, service: UserService = Depends(get_user_service)):
    user_data = User(id=user_id, username=u.username, email=u.email, phone=u.phone, role=u.role, password_hash="")
    return service.UpdateUser(user_id, user_data)

@router.post("/register", response_model=bool)
def RegisterUser(u: UserCreateDTO, service: UserService = Depends(get_user_service)):
    user_data = User(id=0, username=u.username, email=u.email, phone=u.phone, role=u.role, password_hash=u.password)
    return service.CreateUser(user_data)

@router.delete("/{user_id}", response_model=bool)
def DeleteUser(user_id: int, service: UserService = Depends(get_user_service)):
    return service.DeleteUser(user_id)

@router.get("/export/csv")
def ExportUsersCSV(service: UserService = Depends(get_user_service)):
    users = service.GetAllUsers()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', 'Username', 'Email', 'Role'])
    for u in users:
        writer.writerow([u.id, u.username, u.email, u.role])
    
    return Response(
        content=output.getvalue(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=users.csv"}
    )

@router.post("/login")
def Login(login_data: LoginDTO, db: Session = Depends(get_db)):
    # Căutăm utilizatorul în DB
    entity = db.query(UserEntity).filter(UserEntity.username == login_data.username).first()
    if not entity:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    # Notă: Într-o aplicație reală am verifica hash-ul parolei aici.
    # Pentru acest proiect, verificăm parola direct.
    if entity.password_hash != login_data.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")
        
    return entity.ToUser()
