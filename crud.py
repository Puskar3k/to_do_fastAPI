#ill try to use this to seperate crud operations from main.py
import models
from fastapi import HTTPException
import database_models
import database

database_models.Base.metadata.create_all(bind=database.engine)

tasks_pdt=[models.Task(id=1, title="Buy groceries", description="Buy milk, eggs, and bread", completed=False),
              models.Task(id=2, title="Walk the dog", description="Take the dog for a 30-minute walk", completed=True),
              models.Task(id=3, title="Read a book", description="Read 'The Great Gatsby'", completed=False),
              models.Task(id=4, title="Exercise", description="Go for a 5km run", completed=True)
            ]

db=database.Session_local()
db.query()

def return_all_tasks():
    return tasks_pdt

def add_task(task:models.Task) -> models.Task:
    tasks_pdt.append(task)
    return task

def modify_task(task_id:int,task:models.Task):
    for index,existing_task in enumerate(tasks_pdt):
        if existing_task.id==task_id:
            tasks_pdt[index]=task
            return task
    raise HTTPException(status_code=404,detail="Task isnt in the list")

def delete_task(task_id:int):
    for index,existing_task in enumerate(tasks_pdt):
        if existing_task.id==task_id:
            del tasks_pdt[index]
            return {"detail":"Task deleted successfully!"}
    raise HTTPException(status_code=404,detail="Task isnt in the list")