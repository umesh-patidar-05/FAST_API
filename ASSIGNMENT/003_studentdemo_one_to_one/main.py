from fastapi import FastAPI
from database import Base, engine
from models import Student, StudentProfile  # Import models before create_all
from routers.student_router import router as student_router
from routers.profile_router import router as profile_router
from exceptions.student_exception import (
    StudentNotFoundException,
    StudentAlreadyHasProfileException,
)
from exceptions.profile_exception import ProfileNotFoundException
from exception_handler.custom_exception_handler import (
    student_not_found_handler,
    student_profile_exists_handler,
    profile_not_found_handler,
)

app = FastAPI(title="Student One-to-One Relationship API")

Base.metadata.create_all(bind=engine)

app.include_router(student_router)
app.include_router(profile_router)

app.add_exception_handler(StudentNotFoundException, student_not_found_handler)
app.add_exception_handler(StudentAlreadyHasProfileException, student_profile_exists_handler)
app.add_exception_handler(ProfileNotFoundException, profile_not_found_handler)

@app.get("/")
def home():
    return {"message": "Student One-to-One API is running"}
