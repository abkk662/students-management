from sqlalchemy import String, Column, Integer
from app.database import Base

class StudentsTable(Base):
    __tablename__ = "students"
    id = Column(Integer,primary_key = True,autoincrement = True)
    name = Column(String(50))
    gender = Column(String(10))
    age = Column(Integer)