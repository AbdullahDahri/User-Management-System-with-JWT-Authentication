from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str
    age: int
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
class UserResponse(BaseModel):
    id:int
    name:str
    email:str
    age:int
    class Config:
        orm_mode=True
class ChangePassword(BaseModel):
    old_password: str
    new_password: str
class userLogin(BaseModel):
    email: str
    password: str