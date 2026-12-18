from fastapi import FastAPI
from app.core.config import settings
from app.routers.auth import router as auth_router
app = FastAPI(title="Floks API")
app.include_router(auth_router)

@app.get("/health")
async def health():
    return {"status": "ok"}
