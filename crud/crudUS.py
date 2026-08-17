from fastapi import Depends, HTTPException, status
from datetime import datetime, timedelta, timezone
from uuid import uuid4
from sqlmodel import Session, select
from models.users import User
from database import engine, get_session
from crud.crudAuth import get_password_hash

def user_or_404(username: str, session: Session):
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return user

def register(item: User, session: Session, password: str):
    db_user = User(
        user_id=uuid4(),
        username=item.username,
        user_role="AMELE",
        created_at=datetime.now(timezone.utc),
        hashed_password=get_password_hash(password),
        disabled=False,
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

def get_users(session: Session):
    users = session.exec(select(User)).all()
    if users:
        return users
    raise HTTPException(status_code=404, detail="No posts found")

def get_user(session: Session, username: str):
    statement = select(User).where(User.username == username)
    return  session.exec(statement).first()

def delete_user(username: str, session: Session):
    index = user_or_404(username, session)
    session.delete(index)
    session.commit()
    return index