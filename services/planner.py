"""Service written to handle the planning of a house based on user requirements."""
from prompts.planner import PLANNER_PROMPT
from schema.output import PlannerOutput


class PlannerService:
    def __init__(self, llm=None):
        self.llm = llm.with_structured_output(PlannerOutput)

    async def run(self, state):
        message = PLANNER_PROMPT.format_messages(input=state.input)
        return await self.llm.ainvoke(message)