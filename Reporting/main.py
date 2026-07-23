from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Controllers.ReportingController import router as reporting_router

app = FastAPI(title="Zoo Reporting Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(reporting_router)

@app.get("/")
def home():
    return {"service": "Reporting Microservice"}
