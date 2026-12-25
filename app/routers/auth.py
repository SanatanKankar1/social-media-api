from fastapi import APIRouter,Depends,status,HTTPException,Response
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..import database,utlils,models,schema,oauth2

router =APIRouter(tags=["Aunthentication"])
@router.post('/login')
def login(user_credential:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user=db.query(models.User).filter(models.User.email==user_credential.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credential")
    if not utlils.verify_password(user_credential.password,user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Invalid Credential")
    access_token=oauth2.create_accesstoken(data={"user_id":user.id})
    return{"access_token":access_token,"token_type":"bearer"}
