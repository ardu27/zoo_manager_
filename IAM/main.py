from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Infrastructure.database import engine, Base
from Controllers.UserController import router as user_router
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Zoo IAM Service", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)

@app.get("/")
def home():
    return {"service": "IAM Microservice"}

# Controllers will be added here
