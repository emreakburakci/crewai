from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from task_model import Task

app = FastAPI()

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool

@app.get("/tasks")
async def read_tasks():
    tasks = [Task(**task.__dict__) for task in Task.query.all()]
    return {"tasks": tasks}

@app.post("/tasks")
async def create_task(task: Task):
    try:
        db_task = Task(**task.dict())
        db_task.save_to_db()
        return {"message": "Task created successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tasks/{id}")
async def read_task(id: int):
    task = Task.query.filter(Task.id == id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"task": TaskResponse(**task.__dict__)}

@app.put("/tasks/{id}")
async def update_task(id: int, task: Task):
    db_task = Task.query.filter(Task.id == id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")
    try:
        db_task.update(**task.dict())
        return {"message": "Task updated successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/tasks/{id}")
async def delete_task(id: int):
    task = Task.query.filter(Task.id == id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    try:
        task.delete_from_db()
        return {"message": "Task deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))