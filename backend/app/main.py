from pathlib import Path

from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from app.core.config import settings
from app.core import security
from app.database import SessionLocal, engine, Base
from app import models
from app.api import auth, users, transactions, deps, services, admin, messages, chat, loans
from starlette_exporter import PrometheusMiddleware, handle_metrics
from typing import List

# Create tables
Base.metadata.create_all(bind=engine)

def ensure_admin():
    if not settings.ADMIN_PASSWORD:
        return
    with SessionLocal() as db:
        if db.query(models.User).filter(models.User.email == settings.ADMIN_EMAIL).first():
            return
        db.add(models.User(
            email=settings.ADMIN_EMAIL,
            password_hash=security.get_password_hash(settings.ADMIN_PASSWORD),
            name="System Administrator",
            mobile="9999999999",
            role=models.UserRole.ADMIN.value,
            is_active=1,
        ))
        db.commit()

ensure_admin()

# The hosted version serves the built React app from this folder.
STATIC_DIR = Path(__file__).resolve().parent.parent / "static"

app = FastAPI(title=settings.PROJECT_NAME, openapi_url=f"{settings.API_V1_STR}/openapi.json")

# Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(PrometheusMiddleware)
app.add_route("/metrics", handle_metrics)

# Include Routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(users.router, prefix=f"{settings.API_V1_STR}/users", tags=["users"])
app.include_router(transactions.router, prefix=f"{settings.API_V1_STR}/transactions", tags=["transactions"])
app.include_router(services.router, prefix=f"{settings.API_V1_STR}/services", tags=["services"])
app.include_router(admin.router, prefix=f"{settings.API_V1_STR}/admin", tags=["admin"])
app.include_router(messages.router, prefix=f"{settings.API_V1_STR}/admin", tags=["messages"])
app.include_router(chat.router, prefix=f"{settings.API_V1_STR}", tags=["chat"])
app.include_router(loans.router, prefix=f"{settings.API_V1_STR}/loans", tags=["loans"])

@app.get(f"{settings.API_V1_STR}/health")
def health():
    return {"status": "ok"}

if not STATIC_DIR.is_dir():
    @app.get("/")
    def read_root():
        return {"message": "Welcome to SecureBank API"}

# WebSocket Connection Manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/balance")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Echo logic or handle specific messages
            await websocket.send_text(f"Message received: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)

# Added last so that it never hides an API route.
if STATIC_DIR.is_dir():
    @app.get("/{path:path}", include_in_schema=False)
    def serve_frontend(path: str):
        if path.startswith("api/"):
            raise HTTPException(status_code=404, detail="Not found")
        file = (STATIC_DIR / path).resolve()
        if file.is_file() and file.is_relative_to(STATIC_DIR):
            return FileResponse(file)
        return FileResponse(STATIC_DIR / "index.html")
