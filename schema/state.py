from pydantic import BaseModel, Field

from schema.input import PlannerInput
from schema.output import WaterPlan, TreePlan, HousingPlan, EnergyPlan


class PlannerState(BaseModel):
    input: PlannerInput
    
    water_plan: WaterPlan | None = None
    tree_plan: TreePlan | None = None
    housing_plan: HousingPlan | None = None
    energy_plan: EnergyPlan | None = None

    retry_count: int = 3
    debug_logs: list[str] = Field(default_factory=list)
    