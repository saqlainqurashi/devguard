
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agents.developer import run_developer


router = APIRouter(
    prefix="/developer",
    tags=["Developer"]
)


class DeveloperRequest(BaseModel):
    request: str
    analysis: dict
    execution_plan: dict


@router.post("/generate")
async def generate_code(data: DeveloperRequest):

    try:
        result = await run_developer(
            data.request,
            data.analysis,
            data.execution_plan
        )

        return {
            "success": True,
            "development": result.model_dump()
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Development generation failed"
        )
