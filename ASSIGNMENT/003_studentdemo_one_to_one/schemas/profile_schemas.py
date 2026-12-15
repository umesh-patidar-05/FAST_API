from pydantic import BaseModel, ConfigDict

class CreateProfile(BaseModel):
    address: str
    phone: str
    student_id: int

class UpdateProfile(BaseModel):
    address: str
    phone: str

class ResponseProfile(BaseModel):
    profile_id: int
    address: str
    phone: str
    student_id: int
    model_config = ConfigDict(from_attributes=True)
