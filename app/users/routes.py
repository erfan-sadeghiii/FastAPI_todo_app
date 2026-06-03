from fastapi import APIRouter, Path, Depends, HTTPException, Query, status, Response
from users.schemas import *
from typing import List
from users.models import UserModel, Token
from sqlalchemy.orm import Session
from core.database import get_db
from fastapi.responses import JSONResponse
import secrets
from auth.jwt_auth import (
    generate_access_token,
    generate_refresh_token,
    decode_refresh_token,
)

router = APIRouter(tags=["users"])


def generate_token(length=32):
    return secrets.token_hex(length)


@router.post("/register")
async def user_register(request: UserRegisterSchema, db: Session = Depends(get_db)):

    if db.query(UserModel).filter_by(username=request.username.lower()).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="username already exists",
        )

    user_obj = UserModel(username=request.username.lower())
    user_obj.set_password(request.password)
    db.add(user_obj)
    db.commit()

    return JSONResponse(
        status_code=status.HTTP_201_CREATED,
        content={"detail": "user registered successfully"},
    )


@router.post("/login")
async def user_login(
    request: UserLoginSchema, response: Response, db: Session = Depends(get_db)
):
    user_obj = db.query(UserModel).filter_by(username=request.username.lower()).first()

    if not user_obj:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="doesnt exist"
        )
    if not user_obj.verify_password(request.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="passsword incorrect"
        )

    token_obj = Token(user_id=user_obj.id, token=generate_token())
    db.add(token_obj)
    db.commit()
    db.refresh(token_obj)
    access = generate_access_token(user_obj.id)
    refresh = generate_refresh_token(user_obj.id)
    response.set_cookie(key="access", value=access)
    response.set_cookie(key="refresh", value=refresh)
    response.set_cookie(
        key="access",
        value=access,
        httponly=True,  # Can't be accessed by JavaScript (good for security)
        secure=False,  # Set to True in production with HTTPS
        samesite="lax",  # Allows cookies to be sent when navigating to the site
        max_age=900,  # 15 minutes
    )
    response.set_cookie(
        key="refresh",
        value=refresh,
        httponly=True,
        secure=False,  # Set to True in production
        samesite="lax",
        max_age=604800,  # 7 days
    )
    return JSONResponse(
        content={
            "detail": "logged in succesfully",
            "token": token_obj.token,
            "access": access,
            "refresh": refresh,
        }
    )

    # return JSONResponse(status_code=status.HTTP_200_OK, content={"detail": "Login successful"})


@router.post("/refresh-token")
async def user_refresh_token(
    request: UserRefreshTokenSchema, response: Response, db: Session = Depends(get_db)
):
    user_id = decode_refresh_token(request.refresh_token)
    access = generate_access_token(user_id)
    response.set_cookie(
        key="access",
        value=access,
        httponly=True,  # Can't be accessed by JavaScript (good for security)
        secure=False,  # Set to True in production with HTTPS
        samesite="lax",  # Allows cookies to be sent when navigating to the site
        max_age=900,  # 15 minutes
    )
    # response.set_cookie(key="access",value=access)
    return JSONResponse(content={"access": access})
