from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    completed = Column(Boolean)

    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)

    def save_to_db(self):
        # implement your database saving logic here
        pass

    def update(self, **kwargs):
        # implement your database updating logic here
        pass

    def delete_from_db(self):
        # implement your database deletion logic here
        pass