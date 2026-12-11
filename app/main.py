from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Task Manager API",
    description="API для управления задачами",
    version="1.0.0"
)

class TaskCreate(BaseModel):
    title: str
    description: str = ""

class Task(TaskCreate):
    id: int
    completed: bool = False

tasks = []
next_id = 1

@app.get("/")
def home():
    return {"message": "Task Manager API is running"}

@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return tasks

@app.post("/tasks", response_model=Task)
def create_task(data: TaskCreate):
    global next_id
    task = Task(id=next_id, **data.model_dump())
    tasks.append(task)
    next_id += 1
    return task

@app.patch("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, completed: bool):
    for task in tasks:
        if task.id == task_id:
            task.completed = completed
            return task
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")
