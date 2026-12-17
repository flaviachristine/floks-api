from fastapi import FastAPI
from app.core.config import settings
app = FastAPI(title="Floks API")

@app.get("/health")
async def health():
    return {"status": "ok"}


print(settings.database_url)