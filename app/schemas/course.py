from pydantic import BaseModel

class CreateCourse(BaseModel):
    name: str
    price: int
    duration: int
    is_active: bool


class UpdateCourse(CreateCourse):
    pass

class CourseBody(BaseModel):
    id: int
    name: str
    price: int
    duration: int
    is_active: bool