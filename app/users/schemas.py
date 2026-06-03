from pydantic import BaseModel,Field,field_validator
from typing import Optional
from datetime import datetime


class UserLoginSchema(BaseModel):
    username :str = Field(...,max_length=250)
    password :str = Field(...)

class UserRegisterSchema(BaseModel):
    username :str = Field(...,max_length=250)
    password :str = Field(...)
    password_confirm :str = Field(...)

    @field_validator("password_confirm")
    def check_passwords_match(cls,password_confirm,validation):
        if not (password_confirm == validation.data.get("password")):
            raise ValueError("password doesnt match")
        return password_confirm


class UserRefreshTokenSchema(BaseModel):
    refresh_token : str = Field(...)

