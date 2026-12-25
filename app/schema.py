from pydantic import BaseModel ,EmailStr,Field
from datetime import datetime
from typing import Optional
from typing import Annotated

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
class PostCreate(PostBase):
    pass

class UserCreate(BaseModel):
    email:EmailStr
    password:str
class UserOut(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime
    class config():
        orm_mode=True
class Post(PostBase):
    id:int
    created_at:datetime
    owner_id:int
    owner:UserOut
    class config():
        orm_mode=True
class LoginUser(BaseModel):
    email:EmailStr
    password:str
class Token(BaseModel):
    username:str
    password:str
class TokenData(BaseModel):
    id: Optional[int]=None
class Vote(BaseModel):
    post_id:int
    dir:Annotated[int,Field(ge=0,le=1)]
class PostOut(BaseModel):
    post:Post
    votes:int
    class config():
        orm_mode=True
