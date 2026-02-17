from sqlalchemy import Integer ,String ,Boolean ,Column
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Task(Base):
    __tablename__="tasks"
    id = Column(Integer,primary_key=True,Index=True)
    title = Column(String)
    description = Column(String)
    completed = Column(Boolean)