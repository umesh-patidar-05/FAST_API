from pydantic import BaseModel, ConfigDict

class CreateStudent(BaseModel):
    student_name: str
    age: int

class UpdateStudent(BaseModel):
    student_name: str
    age: int

class ResponseStudent(BaseModel):
    student_id: int
    student_name: str
    age: int
    model_config = ConfigDict(from_attributes=True)
