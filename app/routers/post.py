from .. import models,schema,utlils,oauth2
from sqlalchemy.orm import Session
from ..database import get_db
from typing import Optional,List
from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from fastapi.params import Body
from pydantic import BaseModel
from fastapi import Query
from sqlalchemy import func

router=APIRouter(
    prefix="/posts",
    tags=["Posts"]
)
@router.get("/", response_model=List[schema.PostOut])
def get_posts(db: Session = Depends(get_db),
              limit: int = Query(default=10, le=100),
              skip: int = 0,
              search: Optional[str] = ""):

    results = (
        db.query(
            models.post,
            func.count(models.Vote.post_id).label("votes")
        )
        .join(
            models.Vote,
            models.Vote.post_id == models.post.id,
            isouter=True
        )
        .group_by(models.post.id)
        .filter(models.post.title.contains(search))
        .order_by(models.post.id)
        .limit(limit)
        .offset(skip)
        .all()
    )

    return results
      
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.Post)
def create_posts(post:schema.PostCreate,db: Session=Depends(get_db),
                 current_user=Depends(oauth2.get_current_user)):

    new_posts=models.post(owner_id=current_user.id,**post.dict(exclude_none=True))
    db.add(new_posts)
    db.commit()
    db.refresh(new_posts)
    return new_posts
    
@router.get("/{id}", response_model=schema.PostOut)
def get_post(id: int, db: Session = Depends(get_db)):

    post = (
        db.query(
            models.post,
            func.count(models.Vote.post_id).label("votes")
        )
        .join(
            models.Vote,
            models.Vote.post_id == models.post.id,
            isouter=True
        )
        .group_by(models.post.id)
        .filter(models.post.id == id)
        .first()
    )

    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id:{id} not found"
        )

    return post
@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db: Session=Depends(get_db)
                ,current_user = Depends(oauth2.get_current_user)):

    post_query= db.query(models.post).filter(models.post.id == id)
    post=post_query.first()
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} not found ")
    if post.owner_id !=current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="not authorized to perform particular action"
        )
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
@router.put("/{id}",response_model=schema.Post)
def update_posts(id:int,post :schema.PostCreate,db: Session=Depends(get_db)
                 ,current_user = Depends(oauth2.get_current_user)):

    post_query=db.query(models.post).filter(models.post.id == id)
    db_post=post_query.first()
    
    if db_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id: {id} not found ") 
    if db_post.owner_id != current_user.id:
        raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Not authorized to perform requested action"
    ) 
    post_query.update(post.dict(),synchronize_session=False) 
    db.commit()
    
    return post_query.first()
