from fastapi import FastAPI,  Response, status , HTTPException , Depends
from fastapi.params import Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


import models
import schemas
from utils import hash_password
from typing import List

from sqlalchemy.orm import Session
from database import engine, get_db

import routers.user as user_router
import routers.post as post_router
import routers.auth as auth_router
import routers.vote as vote_router
from config import settings




#models.Base.metadata.create_all(bind=engine)

#import ngrok_fastapi
 
app = FastAPI()
#ngrok_fastapi.attach(app, ngrok_fastapi.Config(
#    port=8000,
#))

origins = [
 "*"
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/sqlalchemy")
def test_post(db: Session = Depends(get_db)):
    models.Base.metadata.create_all(bind=engine)
   
    return {"data:": "posts"}

@app.get("/test")
def test(db: Session = Depends(get_db)):
    print( settings.database_username + settings.database_password + settings.database_username )

    
   
    return {"data:": "test"}
app.include_router(user_router.router)
app.include_router(post_router.router)
app.include_router(auth_router.router)
app.include_router(vote_router.router)
