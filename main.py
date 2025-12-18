from fastapi import FastAPI
from models import Tasks
from database import SessionLocal, engine
import database_models

database_models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def greet():
    return {"message": "Hello World"}

tasks = [
    Tasks(name="Task 1", status=False),
    Tasks(name="Task 2", status=True),
    Tasks(name="Task 3", status=False),
    Tasks(name="Task 4", status=True),
    Tasks(name="Task 5", status=False),    
]

def init_db():
    db = SessionLocal()
    for task in tasks:
        try:
            existing_task = db.query(database_models.Task).filter(database_models.Task.name == task.name).first()
            if not existing_task:
                db_task = database_models.Task(name=task.name, status=task.status)
                db.add(db_task)
                db.commit()
        except Exception:
            db.rollback()
    db.close()

init_db()

@app.get("/tasks")
def get_tasks():
    db = SessionLocal()
    db_tasks = db.query(database_models.Task).all()
    db.close()
    return db_tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    db = SessionLocal()
    task = db.query(database_models.Task).filter(database_models.Task.id == task_id).first()
    db.close()
    if not task:
        return {"error": "Task not found"}
    return task

@app.post("/tasks")
def create_task(task: Tasks):
    db = SessionLocal()
    db_task = database_models.Task(name=task.name, status=task.status)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    db.close()
    return db_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Tasks):
    db = SessionLocal()
    task = db.query(database_models.Task).filter(database_models.Task.id == task_id).first()
    if not task:
        db.close()
        return {"error": "Task not found"}
    task.name = updated_task.name
    task.status = updated_task.status
    db.commit()
    db.close()
    return "Task updated successfully"

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    db = SessionLocal()
    task = db.query(database_models.Task).filter(database_models.Task.id == task_id).first()
    if not task:
        db.close()
        return {"error": "Task not found"}
    db.delete(task)
    db.commit()
    db.close()
    return "Task deleted successfully"

# spec-kit