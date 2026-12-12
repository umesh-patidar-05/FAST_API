
from pydantic import BaseModel, ConfigDict

# Request model for creating a department
class DepartmentCreate(BaseModel):
    department_name: str
    location: str


# Request model for updating a department
class DepartmentUpdate(BaseModel):
    department_name: str
    location: str


# Response model
class DepartmentResponse(BaseModel):
    department_id: int
    department_name: str
    location: str

    model_config = ConfigDict(from_attributes=True)