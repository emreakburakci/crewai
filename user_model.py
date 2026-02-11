from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    username = Column(String)
    hashed_password = Column(String)

    def __init__(self, username: str, password: str):
        self.username = username
        self.hashed_password = pbkdf2_sha256.hash(password)