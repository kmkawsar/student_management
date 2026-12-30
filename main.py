from fastapi import FastAPI
from student_model import Student
from database import Base, engine
from course_model import Course
from student_controller import router

app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(router)

