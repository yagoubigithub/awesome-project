
 
from fastapi import APIRouter, Depends, status, HTTPException, APIRouter
from sqlalchemy.orm import Session
from database import get_db
import schemas
import models
from utils import hash_password


router = APIRouter(
    prefix="/users",
    tags=["users"]
)

@router.post("/" ,status_code=status.HTTP_201_CREATED , response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    user.password = hash_password(user.password)
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return  new_user

@router.get("/{id}" , response_model=schemas.UserOut)
def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"user with that id {id} was not found")
    return user