from sqlmodel import Field as sqlField, SQLModel
from uuid import uuid4, UUID
from datetime import datetime, UTC

class UserBase(SQLModel):
    username: str = sqlField(index=True, unique=True)

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    username: str | None = sqlField(index=True, unique=True)

class User(UserBase, table=True):
    user_id: UUID = sqlField(default_factory=uuid4, index=True, primary_key=True)
    user_role: str = sqlField(index=True)
    created_at: datetime = sqlField(default_factory=lambda: datetime.now(UTC))
    hashed_password: str = sqlField(index=True)
    disabled: bool = sqlField(default=False)