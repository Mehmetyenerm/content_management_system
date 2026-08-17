from fastapi import APIRouter, FastAPI, Query, status, Body, HTTPException, Cookie,Header, File, UploadFile
from fastapi.params import Depends
from typing import Annotated, Optional
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlmodel import Field as sqlField, Session, SQLModel, create_engine, select
from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv
import crud.crudAuth as crudAuth
from models.users import User
from models.schemas import Token
from database import get_session

load_dotenv()
SessionDep = Annotated[Session, Depends(get_session)]
router = APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/token")
async def login_for_access_token(session:SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()],) -> Token:
    user = crudAuth.authenticate_user(session, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")))
    access_token = crudAuth.create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")

@router.get("/me/")
async def read_users_me(current_user: Annotated[User, Depends(crudAuth.get_current_active_user)],) -> User:
    return current_user

@router.get("/me/items/")
async def read_own_items(current_user: Annotated[User, Depends(crudAuth.get_current_active_user)],):
    return [{"item_id": "Foo", "owner": current_user.username}]