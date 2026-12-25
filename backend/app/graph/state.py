
from typing import TypedDict, Any


class AgentState(TypedDict, total=False):
    request: str

    supervisor_plan: dict[str, Any]
    execution_plan: dict[str, Any]
    analysis: dict[str, Any]
    development_result: dict[str, Any]
    testing_result: dict[str, Any]
    review_result: dict[str, Any]

    workflow_status: str
    error: str
