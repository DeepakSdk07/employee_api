from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from .auth import SECRET_KEY,ACCESS_TOKEN_EXPIRE_MINUTES,ALGORITHM

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="token")

def get_current_user(token:str=Depends(oauth2_scheme)):
    try:
        jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )