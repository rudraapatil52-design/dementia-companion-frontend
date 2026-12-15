
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import init_db

app = FastAPI(
    title="Dementia Companion API",
    description="Python backend for Dementia Companion",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://rudraapatil52-design.github.io",
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"]
)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def home():
    return {
        "message": "Dementia Companion Backend is running!"
    }

@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "application": "Dementia Companion",
        "backend": "Python FastAPI"
    }
