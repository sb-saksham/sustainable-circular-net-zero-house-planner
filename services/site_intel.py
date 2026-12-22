from prompts.site_intel import SITE_INTEL_PROMPT
from schema.input import PlannerInput
from schema.site_data import SiteData

class SiteIntelService():
    def __init__(self, llm):
        self.structured_llm = llm.with_structured_output(SiteData)
    
    async def run(self, planner_input: PlannerInput) -> SiteData:
        data = planner_input.model_dump()
        data["goals"] = ", ".join(data["goals"])
        messages = SITE_INTEL_PROMPT.format_messages(**data)
        return await self.structured_llm.ainvoke(messages)
