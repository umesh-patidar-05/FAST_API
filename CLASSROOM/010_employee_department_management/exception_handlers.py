
from fastapi import Request
from fastapi.responses import JSONResponse

from exceptions import (
    DepartmentNotFoundException,
    DepartmentAlreadyExistsException,
    EmployeeNotFoundException,
    InvalidEmployeeDataException,
    InvalidDepartmentException
)


# Handler 1: Department Not Found
def department_not_found_handler(
    request: Request,
    exc: DepartmentNotFoundException
):

    return JSONResponse(

        status_code=404,

        content={
            "detail": f"Department with ID {exc.department_id} not found"
        }

    )


# Handler 2: Department Already Exists
def department_already_exists_handler(
    request: Request,
    exc: DepartmentAlreadyExistsException
):

    return JSONResponse(

        status_code=409,

        content={
            "detail": f"Department '{exc.department_name}' already exists"
        }

    )


# Handler 3: Employee Not Found
def employee_not_found_handler(
    request: Request,
    exc: EmployeeNotFoundException
):

    return JSONResponse(

        status_code=404,

        content={
            "detail": f"Employee with ID {exc.employee_id} not found"
        }

    )


# Handler 4: Invalid Employee Data
def invalid_employee_data_handler(
    request: Request,
    exc: InvalidEmployeeDataException
):

    return JSONResponse(

        status_code=400,

        content={
            "detail": exc.message
        }

    )


# Handler 5: Invalid Department
def invalid_department_handler(
    request: Request,
    exc: InvalidDepartmentException
):

    return JSONResponse(

        status_code=400,

        content={
            "detail": f"Department ID {exc.department_id} does not exist"
        }

    )


# Handler 6: Global Exception Handler
def global_exception_handler(
    request: Request,
    exc: Exception
):

    print("Unexpected Error:", repr(exc))

    return JSONResponse(

        status_code=500,

        content={
            "detail": "Internal Server Error"
        }

    )