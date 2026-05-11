from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.auth import (
    router as auth_router
)

from app.websocket.chat_socket import (
    router as websocket_router
)
from app.api.messages import (
    router as message_router
)
app = FastAPI(
    title="Realtime Chat System"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://chatnow-realtime-chat-system.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)

app.include_router(
    websocket_router
)


@app.get("/")
async def root():

    return {
        "message": "Chat backend running"
    }
    
from app.api.presence import (
    router as presence_router
)

app.include_router(
    presence_router,
    prefix="/presence",
    tags=["Presence"]
)

app.include_router(
    message_router,
    prefix="/messages",
    tags=["Messages"]
)