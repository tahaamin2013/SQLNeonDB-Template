# main.py
from fastapi import FastAPI, Depends
from sqlmodel import Session, select
from models import Task
from database import get_session

app = FastAPI()

@app.get("/tasks")
def show_tasks(session: Session = Depends(get_session)):
    tasks = session.exec(select(Task)).all()
    return tasks
