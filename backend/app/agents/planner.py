from typing import Literal

from pydantic import BaseModel, Field

from app.services.llm import llm


class SubTask(BaseModel):
    task_id: int

    assigned_agent: Literal[
        "analyst",
        "developer",
        "tester",
        "reviewer"
    ]

    description: str

    dependencies: list[int] = Field(default_factory=list)


class ExecutionPlan(BaseModel):
    objective: str

    subtasks: list[SubTask]

    requires_human_approval: bool = False


planner_llm = llm.with_structured_output(ExecutionPlan)


async def run_planner(
    user_request: str,
    supervisor_plan: dict
) -> ExecutionPlan:

    system_prompt = """
    You are the Planner Agent of DevGuard AI.

    Your responsibility is to convert high-level
    software engineering tasks into executable subtasks.

    Available agents:

    1. analyst:
       Inspects repositories and analyzes source code.

    2. developer:
       Implements code changes.

    3. tester:
       Creates and executes tests.

    4. reviewer:
       Reviews code quality and security.

    Rules:

    - Break complex requests into smaller tasks.
    - Assign each task to the appropriate agent.
    - Define task dependencies.
    - Use sequential dependencies where necessary.
    - Do not assign tasks to unavailable agents.
    - Require human approval for sensitive operations.
    - Do not claim that tasks have been completed.
    """

    response = await planner_llm.ainvoke([
        ("system", system_prompt),
        (
            "human",
            f"""
            User Request:
            {user_request}

            Supervisor Analysis:
            {supervisor_plan}
            """
        )
    ])

    return response
