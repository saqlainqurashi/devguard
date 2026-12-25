from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agents.planner import run_planner

router = APIRouter(
    prefix="/planner",
    tags=["Planner"]
)


class PlannerRequest(BaseModel):
    request: str = Field(min_length=5, max_length=5000)
    supervisor_plan: dict


@router.post("/plan")
async def create_execution_plan(data: PlannerRequest):

    try:
        result = await run_planner(
            data.request,
            data.supervisor_plan
        )

        return {
            "success": True,
            "execution_plan": result.model_dump()
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Planner execution failed"
        )