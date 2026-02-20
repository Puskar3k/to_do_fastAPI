#Creating a to_do_app's baclend part using FastAPI framework
#stores id,task_title,task_description,is_completed
#Fastapi+sqlalchemy+postgresql(pgadmin4)
#database name:to_do_app (same server as inventory_app)
from fastapi import FastAPI,Depends, HTTPException
import crud
from models import Task
import database
from sqlalchemy.orm import Session

app=FastAPI()

def get_db():
    db=database.Session_local()
    try:
        yield db
    finally:
        db.close()

@app.get("/tasks/")
def read_all_tasks(db:Session=Depends(get_db)):
    return crud.return_all_tasks(db)

@app.get("/tasks/{task_id}")
def read_task(task_id:int, db:Session=Depends(get_db)):
    return crud.return_a_task(task_id,db)

@app.post("/tasks/")
def write_tasks( task : Task, db:Session=Depends(get_db)):
    return crud.add_task(task,db)

@app.put("/tasks/{task_id}")
def update_task( task_id : int, task: Task, db:Session=Depends(get_db)):
    return crud.modify_task(task_id,task,db)

@app.delete("/tasks/{task_id}")
def remove_task(task_id:int, db:Session=Depends(get_db)):
    return crud.delete_task(task_id,db)