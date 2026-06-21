from prompts.water_planner import WATER_PLANNER_PROMPT
from schema.input import PlannerInput
from schema.site_data import SiteData
from schema.output import WaterPlan

class WaterPlannerService:
    def __init__(self, llm):
        self.structured_llm = llm.with_structured_output(WaterPlan)

    async def run(self, planner_input: PlannerInput, site_data: SiteData) -> WaterPlan:
        data = {
            **site_data.model_dump(),
            "land_area": planner_input.land_area,
            "budget": planner_input.budget,
            "goals": ", ".join(planner_input.goals),
        }
        messages = WATER_PLANNER_PROMPT.format_messages(**data)
        return await self.structured_llm.ainvoke(messages)