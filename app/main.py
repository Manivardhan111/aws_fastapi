
from fastapi import FastAPI
from app.routers.student import router as student_router

app = FastAPI(
    title="Student Management API",
    description="Backend API for managing student records and profile images",
    version="1.0.0"
)

app.include_router(student_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
