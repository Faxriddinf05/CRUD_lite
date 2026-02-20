from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from app.database.connection import get_db
from app.models.course import Course
from app.schemas.course import CreateCourse, UpdateCourse, CourseBody

course_router = APIRouter(tags=["Course"], prefix="/course")

@course_router.get('/', response_model=list[CourseBody])
def get_course(db = Depends(get_db)):
    return db.execute(select(Course)).scalars().all()

@course_router.post('/')
def add_course(data: CreateCourse, db = Depends(get_db)):
    new_course = Course(
        name = data.name,
        price = data.price,
        duration = data.duration,
    )
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course

@course_router.put('/')
def edit_course(course_id: int, data: UpdateCourse, db = Depends(get_db)):
    course = db.execute(select(Course).where(Course.id == course_id)).scalars().first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found !")
    course.name = data.name
    course.price = data.price
    course.duration = data.duration
    db.commit()
    db.refresh(course)
    return course

@course_router.delete('/')
def delete_course(course_id:int, db = Depends(get_db)):
    course = db.execute(select(Course).where(Course.id == course_id)).scalars().first()
    if not course:
        raise HTTPException(404, 'Course not found')
    course.is_active = False
    db.commit()
    db.refresh(course)
    return course