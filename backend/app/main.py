from fastapi import FastAPI
from app.api.auth import router as auth_router
from app.api.workspace import router as workspace_router
from app.api.conversation import router as conversation_router
from app.api.chat import router as chat_router
from app.api.routes import health
from app.services.storage_service import ensure_storage_root
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
ensure_storage_root()
app.include_router(health.router)
app.include_router(auth_router)
app.include_router(workspace_router)
app.include_router(conversation_router)
app.include_router(chat_router)
    