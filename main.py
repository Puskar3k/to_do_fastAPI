#Creating a to_do_app's baclend part using FastAPI framework
#stores id,task_title,task_description,is_completed
#Fastapi+sqlalchemy+postgresql(pgadmin4)
#database name:to_do_app (same server as inventory_app)
from fastapi import FastAPI
import crud
from models import Tasks

app=FastAPI()

@app.get("/tasks/")
def read_all_tasks():
    return crud.return_all_tasks()

@app.post("/tasks/")
def write_tasks( task : Tasks ):
    return crud.add_task( task )