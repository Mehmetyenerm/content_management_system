from fastapi import  HTTPException
from uuid import UUID
from sqlmodel import Session, select
from sqlalchemy import or_
from models.posts import Post
from database import engine

def post_or_404(post_id: UUID, session: Session):
    post = session.get(Post, post_id)
    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )
    return post

def search_posts(session:Session, keywords: list[str]):
    conditions = []
    for keyword in keywords:
        conditions.extend([
            Post.title.ilike(f"%{keyword}%"),
            Post.content.ilike(f"%{keyword}%"),
            Post.author.ilike(f"%{keyword}%"),
            Post.category.ilike(f"%{keyword}%"),
        ])
    statement = select(Post).where(or_(*conditions))
    posts = session.exec(statement).all()
    return posts

def get_post(post_id: UUID, session: Session):
    return post_or_404(post_id, session)

def get_posts(session: Session):
    posts = session.exec(select(Post)).all()
    if posts:
        return posts
    raise HTTPException(status_code=404, detail="No posts found")


def create_post(item: Post, session: Session):
    db_post = Post(
        title=item.title,
        content=item.content,
        author=item.author,
        category=item.category,
        image_name=item.image_name,
        image_url=item.image_url,
    )
    session.add(db_post)
    session.commit()
    session.refresh(db_post)
    return db_post

def update_post(post_id: UUID, item: Post, session: Session):
    id_or = post_or_404(post_id, session)
    item_data = item.model_dump(exclude_unset=True)
    id_or.sqlmodel_update(item_data)
    session.add(id_or)
    session.commit()
    session.refresh(id_or)
    return id_or

def delete_post(post_id: UUID, session: Session):
    index = post_or_404(post_id, session)
    session.delete(index)
    session.commit()
    return index