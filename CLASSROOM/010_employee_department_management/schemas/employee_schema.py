from pydantic import BaseModel, ConfigDict

# Request model for creating an employee
class EmployeeCreate(BaseModel):
    employee_name: str
    salary: float
    department_id: int


# Request model for updating an employee
class EmployeeUpdate(BaseModel):
    employee_name: str
    salary: float
    department_id: int


# Response model
class EmployeeResponse(BaseModel):
    employee_id: int
    employee_name: str
    salary: float
    department_id: int

    # model_config = ConfigDict(from_attributes=True)