
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.llm import generate_response


router = APIRouter(prefix="/llm", tags=["LLM"])


class PromptRequest(BaseModel):
    prompt: str


@router.post("/generate")
async def generate(request: PromptRequest):

    try:
        response = await generate_response(request.prompt)

        return {
            "success": True,
            "response": response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="LLM generation failed"
        )
