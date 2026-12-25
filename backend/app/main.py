from fastapi import FastAPI
from app.config import settings
from app.api.llm import router as llm_router
from app.api.supervisor import router as supervisor_router
from app.api.analyst import router as analyst_router
from app.api.planner import router as planner_router
from app.api.developer import router as developer_router
from app.api.tester import router as tester_router
from app.api.reviewer import router as reviewer_router
from app.api.workflow import router as workflow_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.include_router(llm_router)
app.include_router(supervisor_router)
app.include_router(analyst_router)
app.include_router(planner_router)
app.include_router(developer_router)
app.include_router(tester_router)
app.include_router(reviewer_router)
app.include_router(workflow_router)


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

