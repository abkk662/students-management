from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.courses import CourseCreate, CourseResponse
from app.auth import get_current_user
from app.crud.courses import (
    get_course as crud_get_course,
    list_courses as crud_list_courses,
    create_course as crud_create_course,
    update_course as crud_update_course,
    delete_course as crud_delete_course,
)

router = APIRouter(dependencies=[Depends(get_current_user)])


@router.get("/courses/{course_id}", response_model=CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    return crud_get_course(db, course_id)


@router.get("/courses", response_model=list[CourseResponse])
def list_courses(db: Session = Depends(get_db)):
    return crud_list_courses(db)


@router.post("/courses", response_model=CourseResponse)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    return crud_create_course(db, course)


@router.put("/courses/{course_id}", response_model=CourseResponse)
def update_course(course_id: int, course: CourseCreate, db: Session = Depends(get_db)):
    return crud_update_course(db, course, course_id)


@router.delete("/courses/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    return crud_delete_course(db, course_id)
