from fastapi import FastAPI

from pydantic import BaseModel

app = FastAPI()
class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str

students = []
@app.post("/students")
def add_student(student: Student):
    students.append(student)
    return {
        "message": "studentd added successfully",
        "students": student
    }    

@app.get("/students")
def get_students():
    return {
        "total studnets": len(students),
        "students": students
    }


@app.get("/students/{student_id}")
def get_students(student_id:int):
    for student in students:
        if student.id == student_id:
            return student
    return {
        "message": "student not found"
    }



@app.put("/students/{student_id}")
def update_student( student_id : int, updated_student: Student):
    for student in students:
        if student.id == student_id:
            student.name = updated_student.name
            student.age = updated_student.age
            student.course = updated_student.course
            return {
                "message": "student  updated successfuly",
                "student": student
            }
    return {
        "message": "student  not found"
    }    




@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student.id == student_id:
            students.remove(student)
            return {
                "message": "student delete successfully"
            }
    return {
        "message": "student not found"
    }