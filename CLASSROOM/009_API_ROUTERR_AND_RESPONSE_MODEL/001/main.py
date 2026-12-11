
from fastapi import FastAPI
from routers import student, course, teacher


app = FastAPI()
app.include_router(student.router)
app.include_router(course.router)
app.include_router(teacher.router)

@app.get("/")
def home():
    
    return {   
      "message": "welcome to our website"
        }