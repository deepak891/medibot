from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from medibot.api.routers.collections import router as collection_router
from medibot.api.routers.chat_router import router as chat_router
from medibot.api.routers.health_router import router as health_router
from medibot.api.routers.auth_router import router as auth_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(collection_router)