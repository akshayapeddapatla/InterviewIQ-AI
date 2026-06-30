"""
InterviewIQ-AI
Main Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import (
    PROJECT_NAME,
    API_VERSION,
    API_DESCRIPTION
)

from .database import Base, engine

# Import database models
from .models.interview import Interview
from .models.answer import Answer
from .models.interview_question import InterviewQuestion

# Create database tables
Base.metadata.create_all(bind=engine)

# Routers
from .routers.interview import router as interview_router
from .routers.evaluation import router as evaluation_router
from .routers.report import router as report_router

app = FastAPI(
    title=PROJECT_NAME,
    version=API_VERSION,
    description=API_DESCRIPTION
)

# CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routers

app.include_router(interview_router)
app.include_router(evaluation_router)
app.include_router(report_router)


@app.get("/")
def root():
    return {
        "message": "InterviewIQ-AI Backend Running Successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "Running",
        "version": API_VERSION
    }