#Creating a to_do_app's baclend part using FastAPI framework
#stores id,task_title,task_description,is_completed
#Fastapi+sqlalchemy+postgresql(pgadmin4)
#database name:to_do_app (same server as inventory_app)
from fastapi import FastAPI
import crud
from models import Task
import database_models 

app=FastAPI()

@app.get("/tasks/")
def read_all_tasks():
    return crud.return_all_tasks()

@app.post("/tasks/")
def write_tasks( task : Task ):
    return crud.add_task( task )

@app.put("/tasks/{task_id}")
def update_task( task_id : int, task: Task):
    return crud.modify_task( task_id, task )

@app.delete("/tasks/{task_id}")
def remove_task(task_id:int):
    return crud.delete_task(task_id)