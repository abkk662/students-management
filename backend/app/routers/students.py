from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.students import StudentCreate, StudentResponse
from app.auth import get_current_user
from app.crud.students import (
    get_student as crud_get_student,
    list_students as crud_list_students,
    create_student as crud_create_student,
    update_student as crud_update_student,
    delete_student as crud_delete_student,
)

router = APIRouter(dependencies=[Depends(get_current_user)])


@router.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    return crud_get_student(db, student_id)


@router.get("/students", response_model=list[StudentResponse])
def list_students(db: Session = Depends(get_db)):
    return crud_list_students(db)


@router.post("/students", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return crud_create_student(db, student)


@router.put("/students/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student: StudentCreate, db: Session = Depends(get_db)):
    return crud_update_student(db, student, student_id)


@router.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    return crud_delete_student(db, student_id)
