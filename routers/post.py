from fastapi import APIRouter, Depends, status, HTTPException 
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from oauth2 import get_current_user
import schemas
import models

from typing import List , Optional

router = APIRouter(
    prefix="/posts",
    tags=["posts"]
)

@router.get("/", response_model=List[schemas.PostOut])
def get_posts( db: Session = Depends(get_db) , limit: int = 10, skip:int = 0 , search : Optional[str] = ""):
  
    posts = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()
   
    
    return posts

@router.post("/" ,status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db), current_user : models.User = Depends(get_current_user)):
    
    
    post_data = post.dict()
   

    
   
    new_post = models.Post(owner_id=current_user.id,**post_data)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return  new_post

@router.get("/{id}" , response_model=schemas.PostOut)
def get_post(id: int, db: Session = Depends(get_db)):
    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="post not found")
    return post

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db)  , current_user : models.User = Depends(get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()

    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id: {id} does not exist")

    if post.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="Not authorized to perform requested action")

    post_query.delete(synchronize_session=False)
    db.commit()

@router.put("/{id}" , response_model=schemas.Post)
def update_post(id: int, post: schemas.PostCreate, db: Session = Depends(get_db), current_user : models.User = Depends(get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    updated_post = post_query.first()
    print(post.dict())
    if not updated_post:
        raise HTTPException(status_code=404, detail="post not found")
    post_query.update(post.dict(exclude_none=True), synchronize_session=False)
    db.commit()
    return  updated_post
    