
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agents.supervisor import run_supervisor


router = APIRouter(
    prefix="/supervisor",
    tags=["Supervisor"]
)


class SupervisorRequest(BaseModel):
    request: str = Field(min_length=5, max_length=5000)


@router.post("/plan")
async def create_plan(data: SupervisorRequest):

    try:
        plan = await run_supervisor(data.request)

        return {
            "success": True,
            "plan": plan.model_dump()
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Supervisor execution failed"
        )
