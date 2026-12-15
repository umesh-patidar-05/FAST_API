from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.student import Student
from schemas.student_schemas import CreateStudent, UpdateStudent, ResponseStudent
from exceptions.student_exception import StudentNotFoundException

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=ResponseStudent, status_code=201)
def create_student(data: CreateStudent, db: Session = Depends(get_db)):
    student = Student(student_name=data.student_name, age=data.age)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@router.get("/", response_model=list[ResponseStudent])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@router.get("/{student_id}", response_model=ResponseStudent)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if student is None:
        raise StudentNotFoundException()
    return student

@router.put("/{student_id}", response_model=ResponseStudent)
def update_student(student_id: int, data: UpdateStudent, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if student is None:
        raise StudentNotFoundException()
    student.student_name = data.student_name
    student.age = data.age
    db.commit()
    db.refresh(student)
    return student

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.student_id == student_id).first()
    if student is None:
        raise StudentNotFoundException()
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}
