from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.api.workspace import router as workspace_router
from app.api.routes import health

app = FastAPI()

app.include_router(health.router)
app.include_router(auth_router)
app.include_router(workspace_router)
