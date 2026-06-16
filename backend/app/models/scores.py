from sqlalchemy import String, Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class ScoresTable(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey("students.id",ondelete="CASCADE"),nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id",ondelete="CASCADE"),nullable=False)
    score = Column(Integer)
    student = relationship("StudentsTable",backref="scores")
    course = relationship("CoursesTable", backref = "scores")