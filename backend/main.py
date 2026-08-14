from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session 
from database import engine, Base, sessionLocal
from models import Task
from schema import TaskCreate
from crud import create_task, get_tasks

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = sessionLocal()

    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Todo API is successfully running!"}

@app.post("/tasks")
def add_task(task: TaskCreate, db: Session = Depends(get_db)):
    return create_task(db, task)


@app.get("/tasks")
def read_tasks(db: Session = Depends(get_db)):
    return get_tasks(db)