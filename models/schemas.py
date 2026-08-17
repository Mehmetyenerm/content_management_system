from sqlmodel import Field as sqlField, SQLModel
from uuid import uuid4, UUID
from datetime import datetime, UTC

class Token(SQLModel):
    access_token: str
    token_type: str

class TokenData(SQLModel):
    username: str | None = None