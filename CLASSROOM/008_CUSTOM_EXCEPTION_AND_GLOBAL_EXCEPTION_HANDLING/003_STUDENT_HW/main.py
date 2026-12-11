
from fastapi import FastAPI, status, HTTPException, Depends
from starlette.middleware.sessions import Session

from database import Base, engine, sessionlocal, get_db
from models import Student
from schemas import Studentschemas
from exceptions import StudentAlreadyExistsException,StudentNotFoundException,InvalidStudentDataException
from exception_handlers import student_not_found_handler,student_already_exist_handler,invalid_student_data_handler,global_exception_handler

app = FastAPI()

Base.metadata.create_all(bind=engine)

# register exception

app.add_exception_handler(StudentNotFoundException,student_not_found_handler)
app.add_exception_handler(StudentAlreadyExistsException,student_already_exist_handler)
app.add_exception_handler(InvalidStudentDataException,invalid_student_data_handler)
app.add_exception_handler(Exception,global_exception_handler)



@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(student: Studentschemas,db:Session=Depends(get_db)):


    existing_student = db.query(Student).filter(Student.id == student.id).first()
    if existing_student:

        raise StudentAlreadyExistsException(student.id)

    if student.age<0:
        raise InvalidStudentDataException("age should be greater than 0")

    new_student = Student(id=student.id, name=student.name, age=student.age, course=student.course)
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    db.close()
    return new_student

@app.get("/students/{student_id}",status_code=status.HTTP_200_OK)
def get_student(student_id:int,db:Session=Depends(get_db)):

    student=db.query(Student).filter(Student.id==student_id).first()


    if student is None:
        raise StudentNotFoundException(student_id)
    return student

@app.get("/students",status_code=status.HTTP_200_OK)
def get_all_student(db:Session=Depends(get_db)):

    student=db.query(Student).all()

    return student

@app.delete("/student/{student_id}",status_code=status.HTTP_200_OK)
def delete_student(student_id:int,db:Session=Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if student is None:

        raise StudentNotFoundException(student_id)
    else:
        db.delete(student)

    return student

@app.put("/student/{student_id}")
def update_student(student_id:int,student:Studentschemas,db:Session=Depends(get_db)):

    existing_student= db.query(Student).filter(Student.id == student_id).first()


    if existing_student is None:
        raise StudentNotFoundException(student_id)
    else:
        existing_student.name = student.name
        existing_student.age = student.age
        existing_student.course=student.course
        return existing_student


@app.get("/student/search",status_code=status.HTTP_200_OK)
def search_student(name: str,db:Session=Depends(get_db)):

    studs = db.query(Student).filter(Student.name == name).all()

    if studs is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="student not exists")

    return studs


# partial search

@app.get("/students/search/partial",status_code=status.HTTP_200_OK)
def search_student(name: str,db:Session=Depends(get_db)):

    studs = db.query(Student).filter(Student.name.like("%" + name + "%")).all()

    if studs is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="student not exists")
    return studs