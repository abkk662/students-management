from app.database import Base
from sqlalchemy import Column,Integer,String

class UsersTable(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True,index=True)
    username = Column(String(200),unique=True,index=True)
    hashed_password = Column(String(100))
