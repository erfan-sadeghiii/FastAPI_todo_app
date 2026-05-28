from fastapi import APIRouter , Path ,Depends,HTTPException,Query,status
from users.schemas import *
from typing import List
from users.models import UserModel,Token
from sqlalchemy.orm import Session
from core.database import get_db
from fastapi.responses import JSONResponse
import secrets


router = APIRouter(tags=["users"])


def generate_token(length=32):
    return secrets.token_hex(length)




@router.post("/register")
async def user_register(request: UserRegisterSchema, db: Session = Depends(get_db)):
    
    if (db.query(UserModel).filter_by(username=request.username.lower()).first()):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="username already exists",)
    
    user_obj = UserModel(username=request.username.lower())
    user_obj.set_password(request.password)
    db.add(user_obj)
    db.commit()
    
    return JSONResponse(status_code=status.HTTP_201_CREATED,content={"detail": "user registered successfully"})

@router.post("/login")
async def user_login(request: UserLoginSchema, db: Session = Depends(get_db)):
    user_obj = db.query(UserModel).filter_by(username=request.username.lower()).first()

    if not user_obj :
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="doesnt exist")
    if not user_obj.verify_password(request.password) :
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="passsword incorrect")
    
    token_obj = Token(user_id = user_obj.id , token =generate_token())
    db.add(token_obj)
    db.commit()
    db.refresh(token_obj)
    return JSONResponse(content={"detail":"logged in succesfully","token":token_obj.token})




    # return JSONResponse(status_code=status.HTTP_200_OK, content={"detail": "Login successful"})