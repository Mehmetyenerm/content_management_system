from fastapi import APIRouter, FastAPI, Query, status, Body, HTTPException, Cookie,Header, File, UploadFile
from fastapi.params import Depends
from typing import Annotated, Optional
from sqlmodel import Field as sqlField, Session, SQLModel, create_engine, select
import crud.crudUS as crudUS
from models.users import UserCreate
from database import get_session

SessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter(
    prefix="/users",
    tags=["User"]
)

@router.get("/")
async def get_users(session: SessionDep):
    return crudUS.get_users(session)

@router.get("/{username}")
async def get_user(session: SessionDep, username: str):
    return crudUS.get_user(session, username)

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def create_user(item: UserCreate, session: SessionDep, password: str):
    item = crudUS.register(item, session, password)
    return {"message": "Created", "username": str(item.username)}

@router.delete("/{username}")
async def delete_post(username: str, session: SessionDep):
    index = crudUS.delete_user(username, session)
    return {"message": "Deleted", "username": str(index.username)}