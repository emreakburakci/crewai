from fastapi import FastAPI, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from passlib.hash import pbkdf2_sha256
from sqlalchemy.orm import sessionmaker
from user_model import User

app = FastAPI()

Session = sessionmaker(bind=User)
session = Session()

class Token(BaseModel):
    access_token: str
    token_type: str

@app.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = session.query(User).filter_by(username=form_data.username).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    if not pbkdf2_sha256.verify(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

def create_access_token(data: dict):
    # implement your token creation logic here
    pass