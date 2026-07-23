from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Controllers.NotificationController import router as notification_router
from Infrastructure.database import Base, engine

# Cream tabelele automat daca nu exista
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Zoo Notification Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(notification_router)

@app.get("/")
def home():
    return {"service": "Notification Microservice"}
