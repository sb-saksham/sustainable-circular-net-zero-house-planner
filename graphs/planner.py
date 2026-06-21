from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import StateGraph, START, END

from schema.state import PlannerState

from services.site_intel import SiteIntelService
from services.water_planner import WaterPlannerService
from services.housing_planner import HousingPlannerService


llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.7)
site_intel_service = SiteIntelService(llm=llm)#, mcp_tools=general_tools)
water_service = WaterPlannerService(llm=llm)#, mcp_tools=water_tools)
housing_service = HousingPlannerService(llm=llm)#, mcp_tools=housing_tools)


# Nodes, not complete, only for poc 2 iteration
async def site_intel_node(state: PlannerState) -> dict:
    site_data = await site_intel_service.run(state.input)
    return {
        "site_data": site_data,
        "land_remaining_acres": state.input.land_area,
        "budget_remaining_inr": state.input.budget,
    }


async def water_node(state: PlannerState) -> dict:
    plan = await water_service.run(state.input, state.site_data)
    return {
        "water_plan": plan,
        "budget_remaining_inr": state.budget_remaining_inr - plan.construction_cost_inr,
    }


async def housing_node(state: PlannerState) -> dict:
    feedback = ""
    if state.retry_count > 0:
        feedback = (
            f"\nNOTE: Your previous attempt cost ₹{-state.budget_remaining_inr:,.0f} "
            f"over the available budget. Reduce scope accordingly."
        )

    plan = await housing_service.run(
        state.input, state.site_data, state.water_plan,
        land_remaining_acres=state.land_remaining_acres,
        budget_remaining_inr=state.budget_remaining_inr,
        retry_feedback=feedback,
    )
    new_budget_remaining = state.budget_remaining_inr - plan.construction_cost_inr
    new_land_remaining = state.land_remaining_acres - plan.footprint_acres

    update = {
        "housing_plan": plan,
        "budget_remaining_inr": new_budget_remaining,
        "land_remaining_acres": new_land_remaining,
    }
    if new_budget_remaining < 0:
        update["retry_count"] = state.retry_count + 1
        update["debug_logs"] = state.debug_logs + [
            f"housing_plan attempt {state.retry_count + 1} exceeded budget by ₹{-new_budget_remaining:,.0f}"
        ]
    return update


def check_budget(state: PlannerState) -> str:
    if state.budget_remaining_inr < 0 and state.retry_count < 2:
        return "retry"
    return "done"


builder = StateGraph(PlannerState)
builder.add_node("site_intel", site_intel_node)
builder.add_node("water_plan", water_node)
builder.add_node("housing_plan", housing_node)

builder.add_edge(START, "site_intel")
builder.add_edge("site_intel", "water_plan")
builder.add_edge("water_plan", "housing_plan")
builder.add_edge("housing_plan", END)
planner = builder.compile()


__all__ = ["planner"]