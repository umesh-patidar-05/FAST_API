from fastapi import FastAPI,status,Request
from fastapi.responses import JSONResponse
from exceptions import InvalidStudentDataException,StudentNotFoundException,StudentAlreadyExistsException

def student_not_found_handler(request:Request,exc:StudentNotFoundException):
    return JSONResponse(status_code=404,content="Student Not Found")

def student_already_exist_handler(request:Request,exc:StudentAlreadyExistsException):
    return JSONResponse(status_code=409,content="Student Already Exist ")

def invalid_student_data_handler(request:Request,exc:InvalidStudentDataException):
    return JSONResponse(status_code=404,content="Invalid Student Data")

def global_exception_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=500,content="something went wrong")