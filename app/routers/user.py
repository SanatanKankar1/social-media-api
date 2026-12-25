from .. import models,schema,utlils
from sqlalchemy.orm import Session
from ..database import engine,get_db
from typing import Optional,List
from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from fastapi.params import Body
from pydantic import BaseModel
router=APIRouter(
    prefix=("/users"),
    tags=["Users"]
)

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.UserOut)
def create_user(user:schema.UserCreate,db:Session=Depends(get_db)):
    existing=db.query(models.User).filter(models.User.email==user.email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail=f"user with email {user.email} already exist")
    hashed_password=utlils.hash(user.password)
    user.password=hashed_password
    new_user=models.User(**user.dict(exclude_none=True))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
@router.get("/{id}",response_model=schema.UserOut)
def get_user(id:int,db: Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with this id :{id} do not exist ")
    
    return user
