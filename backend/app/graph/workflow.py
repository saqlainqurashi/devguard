from langgraph.graph import StateGraph, START, END
from app.graph.state import AgentState
from app.agents.supervisor import run_supervisor
from app.agents.planner import run_planner
from app.agents.analyst import run_analyst
from app.agents.developer import run_developer
from app.agents.tester import run_tester
from app.agents.reviewer import run_reviewer


# Agent nodes

async def supervisor_node(state: AgentState):
    result = await run_supervisor(state["request"])

    return {
        "supervisor_plan": result.model_dump()
    }


async def planner_node(state: AgentState):
    result = await run_planner(
        state["request"],
        state["supervisor_plan"]
    )

    return {
        "execution_plan": result.model_dump()
    }


async def analyst_node(state: AgentState):
    result = await run_analyst(state["request"])

    return {
        "analysis": result.model_dump()
    }


async def developer_node(state: AgentState):
    result = await run_developer(
        state["request"],
        state["analysis"],
        state["execution_plan"]
    )

    return {
        "development_result": result.model_dump()
    }


async def tester_node(state: AgentState):
    result = await run_tester(
        state["request"],
        state["analysis"],
        state["development_result"]
    )

    return {
        "testing_result": result.model_dump()
    }


async def reviewer_node(state: AgentState):
    result = await run_reviewer(
        state["request"],
        state["analysis"],
        state["development_result"],
        state["testing_result"]
    )

    return {
        "review_result": result.model_dump(),
        "workflow_status": "completed"
    }


# Build graph

builder = StateGraph(AgentState)

builder.add_node("supervisor", supervisor_node)
builder.add_node("planner", planner_node)
builder.add_node("analyst", analyst_node)
builder.add_node("developer", developer_node)
builder.add_node("tester", tester_node)
builder.add_node("reviewer", reviewer_node)


# Define execution order

builder.add_edge(START, "supervisor")
builder.add_edge("supervisor", "planner")
builder.add_edge("planner", "analyst")
builder.add_edge("analyst", "developer")
builder.add_edge("developer", "tester")
builder.add_edge("tester", "reviewer")
builder.add_edge("reviewer", END)


# Compile graph

workflow = builder.compile()


async def run_workflow(user_request: str):
    initial_state: AgentState = {
        "request": user_request,
        "workflow_status": "running"
    }

    return await workflow.ainvoke(initial_state)
