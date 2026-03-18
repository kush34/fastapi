from pydantic import BaseModel, EmailStr,Field

class User(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    password:str = Field(min_length=5, max_length=15)
    email: EmailStr
    age: int
    
    
class Credentials(BaseModel):
    email:EmailStr
    password:str