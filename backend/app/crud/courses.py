from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.courses import CoursesTable
from app.schemas.courses import CourseCreate, course_response


def get_course(db: Session, course_id: int):
    row = db.query(CoursesTable).filter(CoursesTable.id == course_id).first()
    if not row:
        raise HTTPException(404, f"课程{course_id}不存在")
    return course_response(row)


def list_courses(db: Session):
    rows = db.query(CoursesTable).all()
    return [course_response(r) for r in rows]


def create_course(db: Session, course: CourseCreate):
    r = CoursesTable(name=course.name, credits=course.credits, teacher=course.teacher)
    db.add(r)
    db.commit()
    db.refresh(r)
    return course_response(r)


def update_course(db: Session, course: CourseCreate, course_id: int):
    row = db.query(CoursesTable).filter(CoursesTable.id == course_id).first()
    if not row:
        raise HTTPException(404, f"课程{course_id}不存在")
    row.name = course.name
    row.credits = course.credits
    row.teacher = course.teacher
    db.commit()
    db.refresh(row)
    return course_response(row)


def delete_course(db: Session, course_id: int):
    row = db.query(CoursesTable).filter(CoursesTable.id == course_id).first()
    if not row:
        raise HTTPException(404, f"课程{course_id}不存在")
    db.delete(row)
    db.commit()
    return {"message": f"课程 {row.name} 已删除"}
