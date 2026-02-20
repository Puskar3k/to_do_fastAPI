#ill try to use this to seperate crud operations from main.py
import models
from fastapi import HTTPException,Depends
import database_models
import database
from sqlalchemy.orm import Session

database_models.Base.metadata.create_all(bind=database.engine)

tasks_pdt=[models.Task(id=1, title="Buy groceries", description="Buy milk, eggs, and bread", completed=False),
              models.Task(id=2, title="Walk the dog", description="Take the dog for a 30-minute walk", completed=True),
              models.Task(id=3, title="Read a book", description="Read 'The Great Gatsby'", completed=False),
              models.Task(id=4, title="Exercise", description="Go for a 5km run", completed=True)
            ]



def init_db():
    db=database.Session_local()
    count=db.query(database_models.Task).count()
    if count==0:
        for task in tasks_pdt:
            db.add(database_models.Task(**task.model_dump()))
        db.commit()

init_db()

def return_all_tasks(db:Session ):
    db_tasks=db.query(database_models.Task).all()
    return db_tasks

def return_a_task(task_id:int, db:Session):
    db_task=db.query(database_models.Task).filter(database_models.Task.id==task_id).first()
    if db_task:
        return db_task
    else:
        raise HTTPException(status_code=404,detail="Task isnt in the list")

def add_task(task:models.Task , db:Session) -> models.Task:
    db.add(database_models.Task(**task.model_dump()))
    db.commit()
    return task

def modify_task(task_id:int,task:models.Task, db : Session):
    existing_task=db.query(database_models.Task).filter(database_models.Task.id==task_id).first()
    if existing_task:
        existing_task.title=task.title # type: ignore
        existing_task.description=task.description #type: ignore
        existing_task.completed=task.completed #type: ignore
        db.commit()
        return "product updated successfully!"
    else:
        raise HTTPException(status_code=404,detail="Task isnt in the list")

def delete_task(task_id:int , db : Session):
    existing_task=db.query(database_models.Task).filter(database_models.Task.id==task_id).first()
    if existing_task:
        db.delete(existing_task)
        db.commit()
        return {"detail":"Task deleted successfully!"}
    else:
        raise HTTPException(status_code=404,detail="Task isnt in the list")