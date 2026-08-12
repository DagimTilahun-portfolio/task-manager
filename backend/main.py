from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "completed": False
    }
]

class TaskCreate(BaseModel):
    title: str
    
class TaskUpdate(BaseModel):
    title: str
    completed: bool 

@app.get("/")
def home():
    return {"message": "Hello from FastAPI!"}


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks")
def create_task(task: TaskCreate):

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "completed": False
    }

    tasks.append(new_task)

    return new_task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}

    return {"message": "Task not found"}



@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):

    for existing_task in tasks:
        if existing_task["id"] == task_id:
            existing_task["title"] = task.title
            existing_task["completed"] = task.completed

            return existing_task

    return {"message": "Task not found"}















