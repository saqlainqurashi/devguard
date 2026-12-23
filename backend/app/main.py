from fastapi import FastAPI
from app.config import settings
from app.api.llm import router as llm_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(llm_router)


@app.get("/")
async def root():
    return {
        "model name": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@app.get("/health")
async def health():
    return {
        "status": "Healthy"
    }