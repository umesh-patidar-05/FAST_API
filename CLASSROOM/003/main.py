from fastapi import FastAPI  
app = FastAPI()

@app.get("/students")
def getstudents(city: str = "indore"):
    return{
        "city": city,
        "message": "data fetch successfully"
    }


# http://127.0.0.1:8000/students?city=goa
# {"city":"goa","message":"data fetch successfully"}

# http://127.0.0.1:8000/students
# {"city":"indore","message":"data fetch successfully"}








from fastapi import FastAPI   
app = FastAPI()

@app.get("/students")
def getstudents(active: bool = False):
    return{
        "active": active,
        "message": "data fetch successfully"
    }


# http://127.0.0.1:8000/students
# {"active":false,"message":"data fetch successfully"}


# http://127.0.0.1:8000/students?active=1
# {"active":true,"message":"data fetch successfully"}

# http://127.0.0.1:8000/students?active=no
# {"active":false,"message":"data fetch successfully"}

# http://127.0.0.1:8000/students?active=yes
# {"active":true,"message":"data fetch successfully"}


















from fastapi import FastAPI   
app = FastAPI()

students = [
    {"id":1, "name":"deepika", "city":"indore"},
    {"id":2, "name":"rahul", "city":"bhopal"},
    {"id":3, "name":"dhruv", "city":"indore"},
    {"id":4, "name":"thapaji", "city":"pithampur"}
]


@app.get("/students")
def getstudents():
    return{
        "students":students,
        "message": "data fetched successfully"
    }



@app.get("/students/city")
def getstudents(city:str):
    result = []
    for student in students:
        if student["city"] == city:
            result.append(student)
    return{
        result
    }



# http://127.0.0.1:8000/students
# {"students":[{"id":1,"name":"deepika","city":"indore"},{"id":2,"name":"rahul","city":"bhopal"},{"id":3,"name":"dhruv","city":"indore"},{"id":4,"name":"thapaji","city":"pithampur"}],"message":"data fetched successfully"}













from fastapi import FastAPI   
app = FastAPI()

students = [
    {"id":1, "name":"deepika", "city":"indore", "course": "python"},
    {"id":2, "name":"rahul", "city":"bhopal", "course":  "java"},
    {"id":3, "name":"dhruv", "city":"indore", "course":  "html"},
    {"id":4, "name":"thapaji", "city":"pithampur", "course":  "java"}
]


@app.get("/students")
def getstudents():
    return{
        "students":students,
        "message": "data fetched successfully"
    }



@app.get("/students/city")
def getstudents(city:str, course: str):
    result = []
    for student in students:
        if student["city"] == city and student["course"] == course:
            result.append(student)
    return{
        result
    }                                      


















from fastapi import FastAPI   
app = FastAPI()

students = [
    {"id":1, "name":"deepika", "city":"indore", "course": "python"},
    {"id":2, "name":"rahul", "city":"bhopal", "course":  "java"},
    {"id":3, "name":"dhruv", "city":"indore", "course":  "html"},
    {"id":4, "name":"thapaji", "city":"pithampur", "course":  "java"}
]


@app.get("/students")
def getstudents():
    return{
        "students":students,
        "message": "data fetched successfully"
    }



@app.get("/students/search")
def getstudents(name:str):
    result = []
    for student in students:
        if student["name"].lower() == name.lower():
            result.append(student)
    return{
        "students":result
    }


# http://127.0.0.1:8000/students/search?name=thapaji














@app.get("/students/sort")
def sort_students(order: str = "asc"):
    if order == "asc":
        return sorted(students,key=lambda student: student["name"])
    elif order == "desc":
        return sorted(students,key=lambda student: student["name"], reverse=True)
    else:
        return{
            "message": "invalid sorting order"
        }











from fastapi import FastAPI   
app = FastAPI()

students = [
    {"id":1, "name":"deepika", "city":"indore", "course": "python", "salary": 12000.00},
    {"id":2, "name":"rahul", "city":"bhopal", "course":  "java", "salary": 92000.80},
    {"id":3, "name":"dhruv", "city":"indore", "course":  "html", "salary": 72000.50},
    {"id":4, "name":"thapaji", "city":"pithampur", "course":  "java", "salary": 52000.00}
]


@app.get("/students")
def getstudents():
    return{
        "students":students,
        "message": "data fetched successfully"
    }



@app.get("/students/search")
def getstudents(name:str):
    result = []
    for student in students:
        if student["name"].lower() == name.lower():
            result.append(student)
    return{
        "students":result
    }



@app.get("/students/sort")
def sort_students(order: str = "asc"):
    if order == "asc":
        return sorted(students,key=lambda student: student["salary"])
    elif order == "desc":
        return sorted(students,key=lambda student: student["salary"], reverse=True)
    else:
        return{
            "message": "invalid sorting order"
        }











from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/students")
def add_student(name: str = Body(), age: int = Body()):
    return {"student_name": name,
            "student_age": age,
            "message": "student added successfully"}