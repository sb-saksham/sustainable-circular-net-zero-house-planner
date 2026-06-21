from pydantic import BaseModel, Field

from schema.input import PlannerInput
from schema.output import WaterPlan, TreePlan, HousingPlan, EnergyPlan
from schema.site_data import SiteData

class PlannerState(BaseModel):
    input: PlannerInput
    site_data: SiteData | None = None
    
    water_plan: WaterPlan | None = None
    housing_plan: HousingPlan | None = None
    
    # Will be parallely processed so added in next poc iteration
    # tree_plan: TreePlan | None = None
    # energy_plan: EnergyPlan | None = None

    # WIll have a spearate ledger once we have parallel nodes, for now its just fields in state sbstracted manually
    land_remaining_acres: float | None = None   
    budget_remaining_inr: float | None = None

    retry_count: int = 0
    debug_logs: list[str] = Field(default_factory=list)
    