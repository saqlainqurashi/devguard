
import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.graph.workflow import run_workflow

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/workflow",
    tags=["Multi-Agent Workflow"]
)


class WorkflowRequest(BaseModel):
    request: str = Field(min_length=5, max_length=5000)


@router.post("/run")
async def execute_workflow(data: WorkflowRequest):
    try:
        result = await run_workflow(data.request)

        return {
            "success": True,
            "workflow": result
        }

    except Exception as exc:
        logger.exception("Multi-agent workflow failed")

        raise HTTPException(
            status_code=500,
            detail=f"Workflow failed: {type(exc).__name__}: {str(exc)}"
        ) from exc
