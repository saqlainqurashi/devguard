
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agents.analyst import run_analyst


router = APIRouter(
    prefix="/analyst",
    tags=["Codebase Analyst"]
)


class AnalysisRequest(BaseModel):

    request: str = Field(
        min_length=5,
        max_length=3000
    )


@router.post("/analyze")
async def analyze_repository(data: AnalysisRequest):

    try:
        result = await run_analyst(data.request)

        return {
            "success": True,
            "analysis": result.model_dump()
        }

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid workspace configuration"
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Repository analysis failed"
        )
