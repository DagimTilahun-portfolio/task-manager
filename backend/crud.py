from sqlalchemy.orm import Session
from models import Task
from schema import TaskCreate

def create_task(db: Session, task: TaskCreate):
    new_task = Task(
        title=task.title
    )
    db.add(new_task)
    print("\nORM OBJECT")
    print(new_task)
    print(type(new_task))

    db.comit()
    db.refresh(new_task)
    print("DATABASE GENERATED ID:")
    print(new_task.id)
    return new_task

def get_tasks(db: Session):
    return db.query(Task).all()

















