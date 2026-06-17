from fastapi import FastAPI
from app.routers import students, courses, scores,auth
from app.database import Base, engine


app = FastAPI(title = "学生管理系统")

app.include_router(students.router)
app.include_router(courses.router)
app.include_router(scores.router)
app.include_router(auth.router)

Base.metadata.create_all(engine)

@app.get("/")
def root():
    return {"message" : "学生管理系统"}

