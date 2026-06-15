from sqlalchemy import Column, Integer, String
from app.database import Base

class CoursesTable(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50))
    credits = Column(Integer)
    teacher = Column(String(50))