from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from SQLAlchemy import Session
from app.core.database import get_db
from app.core.security import create_access_token

app = FastAPI()

# @app.post("/auth/signup")
# def signup(name, email, password):
    
