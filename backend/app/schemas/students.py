from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name : str
    gender : str
    age : int

class StudentResponse(StudentCreate):
    id : int

def student_response(row) -> dict:
    return {
        "id" : row.id,
        "name" : row.name,
        "gender" :row.gender,
        "age" : row.age
    }