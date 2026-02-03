#ill try to use this to seperate crud operations from main.py
import models

products_pdt=[models.Tasks(id=1, title="Buy groceries", description="Buy milk, eggs, and bread", completed=False),
              models.Tasks(id=2, title="Walk the dog", description="Take the dog for a 30-minute walk", completed=True)
            ]

def return_all_tasks():
    return products_pdt

def add_task(task:models.Tasks):
    products_pdt.append(task)
    return task