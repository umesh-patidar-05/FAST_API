from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.student import Student
from models.student_profile import StudentProfile
from schemas.profile_schemas import CreateProfile, UpdateProfile, ResponseProfile
from exceptions.student_exception import (
    StudentNotFoundException,
    StudentAlreadyHasProfileException,
)
from exceptions.profile_exception import ProfileNotFoundException

router = APIRouter(prefix="/profiles", tags=["Student Profiles"])

@router.post("/", response_model=ResponseProfile, status_code=201)
def create_profile(data: CreateProfile, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.student_id == data.student_id).first()
    if student is None:
        raise StudentNotFoundException()

    if student.profile is not None:
        raise StudentAlreadyHasProfileException()

    profile = StudentProfile(
        address=data.address,
        phone=data.phone,
        student_id=data.student_id,
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile

@router.get("/", response_model=list[ResponseProfile])
def get_profiles(db: Session = Depends(get_db)):
    return db.query(StudentProfile).all()

@router.get("/{profile_id}", response_model=ResponseProfile)
def get_profile(profile_id: int, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(
        StudentProfile.profile_id == profile_id
    ).first()
    if profile is None:
        raise ProfileNotFoundException()
    return profile

@router.get("/by-student/{student_id}", response_model=ResponseProfile)
def get_profile_by_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if student is None:
        raise StudentNotFoundException()
    if student.profile is None:
        raise ProfileNotFoundException()
    return student.profile

@router.put("/{profile_id}", response_model=ResponseProfile)
def update_profile(profile_id: int, data: UpdateProfile, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(
        StudentProfile.profile_id == profile_id
    ).first()
    if profile is None:
        raise ProfileNotFoundException()
    profile.address = data.address
    profile.phone = data.phone
    db.commit()
    db.refresh(profile)
    return profile

@router.delete("/{profile_id}")
def delete_profile(profile_id: int, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(
        StudentProfile.profile_id == profile_id
    ).first()
    if profile is None:
        raise ProfileNotFoundException()
    db.delete(profile)
    db.commit()
    return {"message": "Profile deleted successfully"}
