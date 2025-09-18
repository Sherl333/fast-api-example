from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from .. import models, schemas, utils, oauth2
from ..database import get_db


router = APIRouter(
   prefix="/users",
   tags=["Users"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserResponse)
def create_user(new_user:schemas.User, db: Session = Depends(get_db)):
    hashed_password = utils.pwd_context.hash(new_user.password)
    new_user.password = hashed_password
    user = models.Users(**new_user.dict())

    db.add(user)
    try:
        db.commit()
        db.refresh(user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,  # 409 = conflict
            detail=f"User with email {new_user.email} already exists"
        )

    return user

@router.get("/{id}", response_model=schemas.UserResponse)
def get_user(id:int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    user = db.query(models.Users).filter(models.Users.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
