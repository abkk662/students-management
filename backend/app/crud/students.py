from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.students import StudentsTable
from app.schemas.students import StudentCreate, student_response


def get_student(db: Session, student_id: int):
    row = db.query(StudentsTable).filter(StudentsTable.id == student_id).first()
    if not row:
        raise HTTPException(404, f"学生{student_id}不存在")
    return student_response(row)


def list_students(db: Session):
    rows = db.query(StudentsTable).all()
    return [student_response(r) for r in rows]


def create_student(db: Session, student: StudentCreate):
    r = StudentsTable(name=student.name, gender=student.gender, age=student.age)
    db.add(r)
    db.commit()
    db.refresh(r)
    return student_response(r)


def update_student(db: Session, student: StudentCreate, student_id: int):
    row = db.query(StudentsTable).filter(StudentsTable.id == student_id).first()
    if not row:
        raise HTTPException(404, f"学生{student_id}不存在")
    row.name = student.name
    row.gender = student.gender
    row.age = student.age
    db.commit()
    db.refresh(row)
    return student_response(row)


def delete_student(db: Session, student_id: int):
    row = db.query(StudentsTable).filter(StudentsTable.id == student_id).first()
    if not row:
        raise HTTPException(404, f"学生{student_id}不存在")
    db.delete(row)
    db.commit()
    return {"message": f"学生 {row.name} 已删除"}

