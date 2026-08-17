from sqlmodel import Field as sqlField, SQLModel
from uuid import uuid4, UUID
from datetime import datetime, UTC

class PostBase(SQLModel):
    title: str = sqlField(index=True)
    content: str = sqlField(index=True)
    author: str = sqlField(index=True)
    category: str = sqlField(index=True)
    image_name: str = sqlField()
    image_url: str = sqlField()

class Post(PostBase, table=True):
    post_id: UUID = sqlField(default_factory=uuid4, index=True, primary_key=True)
    date: datetime = sqlField(default_factory=lambda: datetime.now(UTC))

class PostCreate(PostBase):
    pass

class PostUpdate(PostBase):
    title: str | None = sqlField(index=True, default=None)
    content: str | None = sqlField(index=True, default=None)
    author: str | None = sqlField(index=True, default=None)
    category: str | None = sqlField(index=True, default=None)
    image_name: str | None = sqlField(default=None)
    image_url: str | None = sqlField(default=None)