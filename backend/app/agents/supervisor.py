from pydantic import BaseModel, Field
from typing import Literal

from app.services.llm import llm


class TaskPlan(BaseModel):
    task_type: Literal[
        "code_analysis",
        "code_generation",
        "debugging",
        "testing",
        "code_review",
        "general"
    ]

    objective: str = Field(
        description="Main objective of the user's request"
    )

    required_agents: list[str] = Field(
        description="Agents required to complete the task"
    )

    execution_steps: list[str] = Field(
        description="Ordered steps to complete the task"
    )


supervisor_llm = llm.with_structured_output(TaskPlan)


async def run_supervisor(user_request: str) -> TaskPlan:

    system_prompt = """
    You are the Supervisor Agent of DevGuard AI,
    an AI-powered software engineering platform.

    Your responsibilities:

    1. Understand software engineering requests.
    2. Classify the request.
    3. Identify the agents required.
    4. Create an ordered execution plan.

    Available agents:

    - analyst: Analyzes project structure and source code.
    - developer: Generates or modifies code.
    - tester: Creates and executes tests.
    - reviewer: Reviews code quality and security.

    Rules:

    - Only select agents relevant to the task.
    - Do not claim that code has been modified or tested.
    - Return a structured execution plan.
    """

    response = await supervisor_llm.ainvoke(
        [
            ("system", system_prompt),
            ("human", user_request)
        ]
    )

    return response
