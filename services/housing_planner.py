from prompts.housing_planner import HOUSING_PLANNER_PROMPT
from schema.input import PlannerInput
from schema.site_data import SiteData
from schema.output import WaterPlan, HousingPlan

class HousingPlannerService:
    def __init__(self, llm):
        self.structured_llm = llm.with_structured_output(HousingPlan)

    async def run(
        self,
        planner_input: PlannerInput,
        site_data: SiteData,
        water_plan: WaterPlan,
        land_remaining_acres: float,
        budget_remaining_inr: float,
        retry_feedback: str = "",
    ) -> HousingPlan:
        data = {
            **site_data.model_dump(),
            "water_storage_capacity_liters": water_plan.storage_capacity_liters,
            "water_storage_structures": ", ".join(water_plan.storage_structures),
            "land_remaining_acres": land_remaining_acres,
            "budget_remaining_inr": budget_remaining_inr,
            "goals": ", ".join(planner_input.goals),
            "retry_feedback": retry_feedback,
        }
        messages = HOUSING_PLANNER_PROMPT.format_messages(**data)
        return await self.structured_llm.ainvoke(messages)