from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END

from schema.state import PlannerState
from services.planner import PlannerService

llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.7)
planner_service = PlannerService(llm = llm)

async def generate_plan(state: PlannerState) -> dict:
    result = await planner_service.run(state)
    return result


builder = StateGraph(PlannerState)
builder.add_node("generate_plan", generate_plan)
builder.add_edge(START, "generate_plan")
builder.add_edge("generate_plan", END)
planner = builder.compile()


__all__ = ["planner"]