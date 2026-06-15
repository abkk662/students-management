from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session
from app.config import DATABASE_URL

class Base(DeclarativeBase):
    pass

engine = create_engine(DATABASE_URL)

def get_db():
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()
