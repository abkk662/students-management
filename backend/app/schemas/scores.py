from pydantic import BaseModel, Field

class ScoreCreate(BaseModel):
    student_id : int
    course_id : int
    score : int

class ScoreResponse(BaseModel):
    id : int
    student_name : str
    course_name : str
    score : int

def score_response(row) -> dict:
    return {
        "id" : row.id,
        "student_name" : row.student.name,
        "course_name" : row.course.name,
        "score" : row.score
    }