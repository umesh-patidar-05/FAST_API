from fastapi import FastAPI

from database import engine, SessionLocal, Base
from models import Student
from schemas import StudentSchema

app = FastAPI()

print("aree app started dekho idharrrrrrrrrr")

Base.metadata.create_all(engine)

@app.post("/students")
def add_student(student: StudentSchema):
    session = SessionLocal()
    new_student = Student(id= student.id, name = student.name, age = student.age, course = student.course)
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    session.close()
    return {
        "message": "student added successfully",
        "student": new_student
    }

@app.get("/students")
def get_all_students():
    session = SessionLocal()
    students = session.query(Student).all()
    session.close()
    return students


@app.get("/students/{student_id}")
def get_student(student_id : int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()
    session.close()
    return student


@app.put("/students/{student_id}")
def update_student(student_id : int, student: StudentSchema):
    session= SessionLocal()
    existing_student = session.query(Student).filter(Student.id == student_id).first()
    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.course = student.course
    session.commit()
    session.refresh(existing_student)
    session.close()
    return {
        "message": "student updated successfully",
        "id": existing_student.id,
        "name": existing_student.name

    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()
    if student:
        session.delete(student)
        session.commit()
        session.close()
        return {
            "message": "student delete successfully"
        }
    else:
        return {
            "message": "student not found"
        }





# @app.get("/student/search")
# def search_stuent(name: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.name == name).all()
#     session.close()
#     return {
#        "students" :students
#     }

# # http://127.0.0.1:8000/student/search?name=kushal




# @app.get("/student/search")
# def search_stuent(name: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.name.like("%"+name+"%")).all()
#     session.close()
#     return students
# # http://127.0.0.1:8000/student/search?name=um




# @app.get("/student/search")
# def search_stuent(name: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.name.like(name+"%")).all()
#     session.close()
#     return students




# # in the above exmple perform search by age and search by course
# @app.get("/student/search")
# def search_stuent(age: int, course:str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age == age , Student.course == course).all()
#     session.close()
#     return students





# # find students whose age is greater than the given age
# @app.get("/student/search")
# def search_stuent(age: int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age > age).all()
#     session.close()
#     return students




# # fing the sudent whose age is less than the given age
# @app.get("/student/search")
# def search_stuent(age: int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age < age).all()
#     session.close()
#     return students





# # find students whose age is between 2 values
# @app.get("/student/search")
# def search_stuent(age1: int, age2: int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age.between(age1 ,age2)).all()
#     session.close()
#     return students





# # find students whose age is greter than 18 and course is java
# @app.get("/student/search")
# def search_stuent():
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age > 18 , Student.course == "java").all()
#     session.close()
#     return students







# # find students whose course is java or python
# @app.get("/student/search")
# def search_stuent():
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.course.in_(["java", "python"])).all()
#     session.close()
#     return students





# # find students belong to any course in the given list
# @app.get("/student/search")
# def search_stuent():
#     session = SessionLocal()
#     courses = ["java", "python"]
#     students = session.query(Student).filter(Student.course.in_(courses)).all()
#     session.close()
#     return students



# # find students who are not enrolled in java or python
# @app.get("/student/search")
# def search_stuent():
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.course.not_in(["java", "python"])).all()
#     session.close()
#     return students




# # kuch bhi search kro result aana chaiye 
# from sqlalchemy import or_
# @app.get("/student/search")
# def search_stuent(sear: str):
#     session = SessionLocal()
#     students = session.query(Student).filter( or_(Student.age == int(sear) if sear.isdigit() else False, Student.name == sear, Student.course == sear)).all()
#     session.close()
#     return students




# display all the student in the ascending order of their names
@app.get("/student/asc")
def search_student():
    session = SessionLocal()
    students = session.query(Student).order_by(Student.name.asc()).all()
    session.close()
    return students