from pydantic import BaseModel
class Studentschemas(BaseModel):
    id: int
    name: str
    age: int
    course: str



