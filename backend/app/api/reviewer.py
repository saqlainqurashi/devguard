
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agents.reviewer import run_reviewer


router = APIRouter(
    prefix="/reviewer",
    tags=["Code Reviewer"]
)


class ReviewerRequest(BaseModel):
    request: str
    analysis: dict
    development_result: dict
    testing_result: dict


@router.post("/review")
async def review_code(data: ReviewerRequest):

    try:
        result = await run_reviewer(
            data.request,
            data.analysis,
            data.development_result,
            data.testing_result
        )

        return {
            "success": True,
            "review": result.model_dump()
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Code review failed"
        )
