from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import (create_db_and_tables)
from routers.files import router as files_router
from routers.posts import router as posts_router
from routers.users import router as users_router
from routers.auth import router as auth_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

app.include_router(posts_router)
app.include_router(users_router)
app.include_router(auth_router)
#app.include_router(files_router)