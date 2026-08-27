from fastapi import FastAPI,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from typing import Annotated
from pydantic import BaseModel
from jose import jwt
from jwt.exceptions import InvalidTokenError
from datetime import datetime, timedelta,timezone
from passlib.context import Cryptcontext

SECRET_KEY='kewjkejwrlewr  dj4oujhgejrgjkndfgreugh jrghueirhg jerguiehgierj'
ALGORITHM='HS256'
EXPIRATION_TIME=timedelta(30)
