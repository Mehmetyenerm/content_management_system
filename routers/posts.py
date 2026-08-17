from fastapi import Query, status, HTTPException, APIRouter
from typing import Annotated
from uuid import UUID
from sqlmodel import Session
from fastapi.params import Depends
import crud.crudDB as crudDB
from database import get_session
from models.posts import PostCreate, PostUpdate

SessionDep = Annotated[Session, Depends(get_session)]

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/")
async def get_posts(session: SessionDep, q: Annotated[list[str] | None, Query(max_length=50)] = None):
    if q:
        keywords = [
            k.lower()
            for k in q
        ]
        filtered_results = crudDB.search_posts(session, keywords)
        if filtered_results:
            return filtered_results
        raise HTTPException(status_code=404, detail="No posts found")
    return crudDB.get_posts(session)

@router.get("/{post_id}")
async def get_post(post_id: UUID, session: SessionDep):
    return crudDB.get_post(post_id, session)

@router.post("/" , status_code=status.HTTP_201_CREATED)
async def create_post(item: PostCreate, session: SessionDep):
    item = crudDB.create_post(item, session)
    return {"message": "Created", "post_id": str(item.post_id)}


@router.patch("/{post_id}")
async def update_post(post_id: UUID, item: PostUpdate, session: SessionDep):
    index = crudDB.update_post(post_id, item, session)
    return {"message": "Updated", "post_id": str(index.post_id)}

@router.delete("/{post_id}")
async def delete_post(post_id: UUID, session: SessionDep):
    index = crudDB.delete_post(post_id, session)
    return {"message": "Deleted", "post_id": str(index.post_id)}