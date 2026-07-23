import os
from contextlib import asynccontextmanager
import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from Infrastructure.database import engine, Base
from Controllers.AnimalController import router as animal_router
from Controllers.SpecimenController import router as specimen_router
from Infrastructure.TableEntities.SpecimenEntity import SpecimenEntity, SpecimenImageEntity

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    Base.metadata.create_all(bind=engine)
    yield
    # Shutdown logic (if any) can go here

app = FastAPI(
    title="Zoo Catalog API", 
    description="Microservice for handling Zoo Catalog using Clean Architecture",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

image_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "images")
app.mount("/images", StaticFiles(directory=image_path), name="images")

# Register controller routes
app.include_router(animal_router)
app.include_router(specimen_router)

@app.get("/")
def home():
    return {"message": "Welcome to Zoo Catalog Microservice"}

if __name__ == "__main__":
    # We exclude 'tests' folder from reload to prevent the loop/hang you experienced
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True, reload_excludes=["tests/*"])
