from pydantic import BaseModel, EmailStr #BaseModel → Every schema class will inherit from this to use Pydantic’s validation fea
from typing import Optional #➡️ Optional is used for fields that don’t always need to be provided.
from datetime import datetime


class User(BaseModel):
    email: EmailStr
    password: str
    created_at: Optional[str] = None     

class UserResponse(BaseModel):
    email: EmailStr
    created_at: datetime
    class Config:
        orm_mode = True    
class Posts(BaseModel):
  title:str
  content:str
  upload_status:bool=True
  ratings:Optional[int]=None
  created_at: Optional[str] = None
  owner_id: Optional[int] = None

class UpdatedPost(BaseModel):
    title:Optional[str] = None
    content:Optional[str]= None
    upload_status:Optional[bool]= None
    ratings:Optional[int]=None
    created_at: Optional[str] = None
    owner_id: Optional[int] = None


class PostResponse(BaseModel):
    id: int
    title: str
    upload_status: bool 
    created_at: datetime
    owner_id: int
    owner: Optional['UserResponse'] = None  # Nested user response
    class Config:
        orm_mode = True      #lets Pydantic read data from SQLAlchemy models (ORM objects), not just plain dicts.

  

class Token(BaseModel):
    access_token: str
    token_type: str     

class TokenData(BaseModel):
    id: Optional[int] = None
