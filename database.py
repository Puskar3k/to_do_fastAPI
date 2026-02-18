from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql:puskarsitoula:1234@localhost:5432/to_do_app"

engine=create_engine(db_url)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)