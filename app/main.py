from fastapi import FastAPI
from app.routers.user import user_router
from app.routers.course import course_router


app = FastAPI(title="Test", docs_url='/')


app.include_router(user_router)
app.include_router(course_router)
