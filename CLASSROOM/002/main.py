from fastapi import FastAPI   
app = FastAPI()

@app.get("/students")
def get_students():
    return{"students": "list of students"}

@app.post("/students")
def add_student():
    return{"message": "student added successfully"}

@app.put("/students/{student_id}")
def update_student(student_id: int):
    return{"message": "student updated successfully"}

@app.patch("/students/{student_id}")
def updatepartial_student(student_id: int):
    return{"message": "student partially updated successfully"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return{"student": "student delete successfully"}

# http://127.0.0.1:8000/students
# {"students":"list of students"}








from fastapi import FastAPI   
app = FastAPI()

@app.get("/students/{student_id}")
def get_students(student_id: int):
    return{"student_id": student_id,
           "name": "deepika details fetched"}

# http://127.0.0.1:8000/students/101

{"student_id":101,"name":"deepika details fetched"}










from fastapi import FastAPI   
app = FastAPI()

@app.get("/students/{student_id}/courses/{course_id}")
def get_students(student_id: int, course_id: int):
    return{"student_id": student_id,
           "course_id": course_id,
           "name": "student course details"}

# http://127.0.0.1:8000/students/101/courses/999

# {"student_id":101,"course_id":999,"name":"student course details"}









from fastapi import FastAPI   
app = FastAPI()

@app.get("/students")
def get_students(city: str):
    return{"message": "student city fetched successfully",
           "city": city}
# http://127.0.0.1:8000/students?city=Indore

# {"message":"student city fetched successfully","city":"Indore"}









from fastapi import FastAPI   
app = FastAPI()

@app.get("/students")
def get_students(city: str, course: str):
    return{"message": "student city fetched successfully",
           "city": city,
           "course": course}

# http://127.0.0.1:8000/students?city=Bhopal&course=Java

# {"message":"student city fetched successfully","city":"Bhopal","course":"Java"}