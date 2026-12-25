from jose import JWTError,jwt
from datetime import datetime,timedelta
from . import schema
from .database import get_db
from .import models
from sqlalchemy.orm import Session
from fastapi import Depends,status,HTTPException
from fastapi.security.oauth2 import OAuth2PasswordBearer
from .config import settings
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")
  
SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes
def create_accesstoken(data:dict):
    to_encode=data.copy()
    expire = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt
def token_verify(token:str,credential_exception):
  
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id:str=payload.get("user_id")
        if not id:
            raise credential_exception
        token_data=schema.TokenData(id=id)
    except JWTError:
        raise credential_exception
    return token_data
def get_current_user(token:str=Depends(oauth2_scheme),
                     db: Session = Depends(get_db)):
    credential_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credential",
        headers={"www-authenticate": "bearer"}

    )
    token_data=token_verify(token,credential_exception)
    user=db.query(models.User).filter(models.User.id==token_data.id).first()
    if not user:
        raise credential_exception
    return user
