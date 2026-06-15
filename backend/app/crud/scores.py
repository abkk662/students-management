from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.scores import ScoresTable
from app.models.students import StudentsTable
from app.models.courses import CoursesTable
from app.schemas.scores import ScoreCreate, score_response


def get_score(db: Session, score_id: int):
    row = db.query(ScoresTable).join(StudentsTable).join(CoursesTable).filter(ScoresTable.id == score_id).first()
    if not row:
        raise HTTPException(404, f"成绩{score_id}不存在")
    return score_response(row)


def list_scores(db: Session):
    rows = db.query(ScoresTable).join(StudentsTable).join(CoursesTable).all()
    return [score_response(r) for r in rows]


def create_score(db: Session, score: ScoreCreate):
    student = db.query(StudentsTable).filter(StudentsTable.id == score.student_id).first()
    if not student:
        raise HTTPException(404, f"学生{score.student_id}不存在")
    course = db.query(CoursesTable).filter(CoursesTable.id == score.course_id).first()
    if not course:
        raise HTTPException(404, f"课程{score.course_id}不存在")

    r = ScoresTable(student_id=score.student_id, course_id=score.course_id, score=score.score)
    db.add(r)
    db.commit()
    db.refresh(r)
    return score_response(r)
