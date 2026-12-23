
from langchain_openai import ChatOpenAI

from app.config import settings


llm = ChatOpenAI(
    model=settings.OPENAI_MODEL,
    api_key=settings.OPENAI_API_KEY,
    max_retries=2,
    timeout=30
)


async def generate_response(prompt: str) -> str:
    response = await llm.ainvoke(prompt)

    return response.content
