from fastapi import Request
from fastapi.responses import JSONResponse
from exceptions.student_exception import (
    StudentNotFoundException,
    StudentAlreadyHasProfileException,
)
from exceptions.profile_exception import ProfileNotFoundException

async def student_not_found_handler(request: Request, exc: StudentNotFoundException):
    return JSONResponse(status_code=404, content={"detail": exc.message})

async def profile_not_found_handler(request: Request, exc: ProfileNotFoundException):
    return JSONResponse(status_code=404, content={"detail": exc.message})

async def student_profile_exists_handler(
    request: Request, exc: StudentAlreadyHasProfileException
):
    return JSONResponse(status_code=409, content={"detail": exc.message})
