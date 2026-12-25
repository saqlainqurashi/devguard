
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.agents.tester import run_tester


router = APIRouter(
    prefix="/tester",
    tags=["Testing"]
)


class TesterRequest(BaseModel):
    request: str
    analysis: dict
    development_result: dict


@router.post("/generate")
async def generate_tests(data: TesterRequest):

    try:
        result = await run_tester(
            data.request,
            data.analysis,
            data.development_result
        )

        return {
            "success": True,
            "testing": result.model_dump()
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Test generation failed"
        )
