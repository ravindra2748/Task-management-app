from fastapi import FastAPI
from src.utils.db import engine, Base
from src.tasks.router import task_routes
from src.user.router import user_routes
# from src.tasks import models

Base.metadata.create_all(engine)


app = FastAPI()
app.include_router(task_routes)
app.include_router(user_routes)