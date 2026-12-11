from pydantic import BaseModel

class ProductSchemas(BaseModel):
    id:int
    name:str
    price:int