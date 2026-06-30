"""
Project Configuration
"""

from pathlib import Path

# ==========================
# Project Paths
# ==========================

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_DIR = BASE_DIR / "dataset"
DATABASE_DIR = BASE_DIR / "database"
FRONTEND_DIR = BASE_DIR / "frontend"

DATABASE_FILE = DATABASE_DIR / "interviewiq.db"

# ==========================
# API Configuration
# ==========================

PROJECT_NAME = "InterviewIQ-AI"

API_VERSION = "1.0.0"

API_DESCRIPTION = (
    "AI Powered Interview Preparation Platform "
    "using FastAPI and Sentence Transformers."
)

# ==========================
# AI Model
# ==========================

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

# ==========================
# Interview Settings
# ==========================

MIN_QUESTIONS = 5
MAX_QUESTIONS = 20
DEFAULT_QUESTIONS = 10

SUPPORTED_DIFFICULTIES = [
    "Easy",
    "Medium",
    "Hard"
]

SUPPORTED_ROLES = [
    "python_developer",
    "java_developer",
    "data_analyst",
    "ai_engineer",
    "fullstack_developer",
    "hr_interview"
]