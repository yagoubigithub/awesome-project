from datetime import datetime , timedelta

from fastapi import status, Depends ,HTTPException
from fastapi.security import OAuth2PasswordBearer
import jwt
from jwt.exceptions import InvalidTokenError
import schemas
import database
from sqlalchemy.orm import Session
import models
from config import settings

# SECRET_KEY
# Algorithm
# Expriation time
# to get a string like this run:
# openssl rand -hex 32
SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')




def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp" : expire})
    encode_jwt = jwt.encode(to_encode , SECRET_KEY , algorithm=ALGORITHM )
    return encode_jwt

def verify_access_token (token : str , credintials_exception): 
    try:
        payload = jwt.decode(token , SECRET_KEY , ALGORITHM)
        
        id: int = payload.get("user_id")
        if not id :
            raise credintials_exception
        
        token_data = schemas.TokenData(id=id)
    except InvalidTokenError:
        raise credintials_exception
    return token_data



def get_current_user(token: str = Depends(oauth2_scheme) , db: Session = Depends(database.get_db)) :
    credintials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail=f"Could not validate credentials" , headers={"WWW-Authenticate": "Bearer"})
    token_data  = verify_access_token(token ,credintials_exception)
    user = db.query(models.User).filter(models.User.id == token_data.id).first()

    return user