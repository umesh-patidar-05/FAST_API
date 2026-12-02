# from fastapi import FastAPI, Body

# app = FastAPI()

# @app.post("/students")
# def add_student(student:dict= Body()):
#     return{
#         "message": "student added successfully",
#         "student_id": student["id"],
#         "student_name": student["name"],
#         "student_age": student["age"],
#         "student_city": student["city"]
#     }


# # http://127.0.0.1:8000/students

# # {
# #     "id": 101,
# #     "name": "umesh",
# #     "age": 21,
# #     "city" : "indore"
# # }


# # OUTPUT

# # {
# #     "message": "student added successfully",
# #     "student_id": 101,
# #     "student_name": "umesh",
# #     "student_age": 21,
# #     "student_city": "indore"
# # }
















# from fastapi import FastAPI, Body

# app = FastAPI()

# @app.post("/employees")
# def add_employee(employee:dict= Body()):
#     return{
#         "message": "employee added successfully",
#         "employee_id": employee["id"],
#         "employee_name": employee["name"],
#         "emplyee_salary": employee["salary"],
#         "employee_department": employee["department"]
#     }

# # http://127.0.0.1:8000/employees

# # {
# #     "id": 101,
# #     "name": "umesh",
# #     "salary": 99999999,
# #     "department" : "IT"
# # }



# # OUTPUT

# # {
# #     "message": "employee added successfully",
# #     "employee_id": 101,
# #     "employee_name": "umesh",
# #     "emplyee_salary": 99999999,
# #     "employee_department": "IT"
# # }



























# from fastapi import FastAPI, Body

# app = FastAPI()

# students = [
#     {

#     "id":1,
#     "name": "deepika",
#     "age": 22,
#     "course": "java"
#     },

#     {
    
#     "id":2,
#     "name": "kanak",
#     "age": 21,
#     "course": "python"
#     },

#     {
        
#     "id":3,
#     "name": "bhumika",
#     "age": 20,
#     "course": "Fastapi"
#     }


# ]


# @app.post("/students")
# def add_student(student: dict=Body()):
#     students.append(student)
#     return {
#         "message": "student added successfully",
#         "student": student
#     }

# @app.get("/students")
# def add_students():
#     return students


# @app.get("/students/{student_id}")
# def get_students(student_id:int):
#     for student in students:
#         if student["id"] == student_id:
#             return student
#     return {
#         "message": "student not found"
#     }


















from fastapi import FastAPI, Body
from pydantic import BaseModel
app = FastAPI()

class Student(BaseModel):
    id:int
    name:str
    age: int
    course: str

@app.post("/students")
def add_student(student: Student):
    return {
        "message": "student added successfully",
        "student_id": student.id,
        "student_name": student.name,
        "student_age": student.age,
        "student_course": student.course
    }