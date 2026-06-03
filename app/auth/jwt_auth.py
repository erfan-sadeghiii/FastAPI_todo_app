from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from users.models import UserModel
from core.database import get_db
from sqlalchemy.orm import Session
from datetime import datetime , timedelta
import jwt
from core.config import Setting


security = HTTPBasic()


def get_authenticated_user(
    credentials: HTTPBasicCredentials = Depends(security), 
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    try:
        # Decode the token
        decode = jwt.decode(
            token, 
            Setting.JWT_SEC_KEY, 
            algorithms=["HS256"]
        )
        
        # Check if it's an access token
        token_type = decode.get("type", None)
        if token_type != "access":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type"
            )
        
        # Check expiration time
        exp = decode.get("exp", None)
        if exp is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing expiration"
            )
        
        # Convert exp to datetime if it's a timestamp
      
        if isinstance(exp, (int, float)):
            exp_datetime = datetime.fromtimestamp(exp)
        else:
            exp_datetime = exp
            
        # Check if token is expired
        if exp_datetime < datetime.utcnow():
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired"
            )
        
        # Get user_id from token
        user_id = decode.get("user_id", None)
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )
        
        # Get user from database
        user_obj = db.query(UserModel).filter_by(UserModel.id == user_id).first()
        
        if user_obj is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )
        
        return user_obj
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed"
        )



def generate_access_token(user_id:int , expires_in: int = 60*5)-> str:
    now = datetime.utcnow()

    payload= {
        "type":"access",
        "user_id" :user_id,
        "iat" :now,
        "exp" : now + timedelta(seconds=expires_in)
    }
    return jwt.encode(payload,Setting.JWT_SEC_KEY , algorithm="HS256")
    
def generate_refresh_token(user_id:int , expires_in: int = 3600*24)-> str:
    now = datetime.utcnow()

    payload= {
        "type":"refresh",
        "user_id" :user_id,
        "iat" :now,
        "exp" : now + timedelta(seconds=expires_in)
    }
    return jwt.encode(payload,Setting.JWT_SEC_KEY , algorithm="HS256")






def decode_refresh_token(token):

    try:
        # Decode the token
        decode = jwt.decode(
            token, 
            Setting.JWT_SEC_KEY, 
            algorithms=["HS256"]
        )
        
        # Check if it's an access token
        token_type = decode.get("type", None)
        if token_type != "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type"
            )
        
        # Check expiration time
        exp = decode.get("exp", None)
        if exp is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token missing expiration"
            )
        
        # Convert exp to datetime if it's a timestamp
      
        if isinstance(exp, (int, float)):
            exp_datetime = datetime.fromtimestamp(exp)
        else:
            exp_datetime = exp
            
        # Check if token is expired
        if exp_datetime < datetime.utcnow():
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired"
            )
        
        # Get user_id from token
        user_id = decode.get("user_id", None)
        if user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )
        
     
        
        return user_id
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication failed"
        )
