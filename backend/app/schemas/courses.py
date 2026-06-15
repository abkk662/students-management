from pydantic import BaseModel, Field

class CourseCreate(BaseModel):
    name : str
    credits : int
    teacher : str

class CourseResponse(CourseCreate):
    id : int

def course_response(row) -> dict:
    return {
        "id" : row.id,
        "name" : row.name,
        "credits" :row.credits,
        "teacher" : row.teacher
    }