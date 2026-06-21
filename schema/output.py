from pydantic import BaseModel, Field


class WaterPlan(BaseModel):
    harvesting_methods: list[str] = Field(..., description="Rainwater harvesting techniques used, e.g. rooftop collection, farm pond, percolation pit")
    storage_capacity_liters: float = Field(..., description="Total water storage capacity in liters across all storage structures")
    storage_structures: list[str] = Field(..., description="Storage infrastructure, e.g. underground sump, farm pond, ferrocement tank")
    estimated_monsoon_collection_liters: float = Field(..., description="Estimated water collected during monsoon season in liters")
    daily_demand_liters: float = Field(..., description="Estimated total daily water demand across household, agriculture, livestock")
    summer_supply_gap_liters: float | None = Field(None, description="Shortfall between stored water and summer demand, if any; null if surplus")
    irrigation_method: str = Field(..., description="Primary irrigation method, e.g. drip, sprinkler")
    construction_cost_inr: float = Field(..., description="Estimated cost of water infrastructure in rupees")
    reasoning: str = Field(..., description="Brief explanation of why this design fits the site's hydrology and constraints")


class TreePlan(BaseModel):
    tree_species: str = Field(..., description="Species of tree")
    planting_density: float = Field(..., description="Number of trees per acre")
    growth_rate: float = Field(..., description="Growth rate in cm per year")
    maintenance_schedule: str = Field(..., description="Maintenance schedule")


class HousingPlan(BaseModel):
    housing_type: str = Field(..., description="Overall architectural approach, e.g. passive-cooled mud/CSEB construction")
    room_layout: list[str] = Field(..., description="List of rooms/spaces, e.g. '2 bedrooms', 'hall', 'kitchen', 'work area'")
    footprint_sqft: float = Field(..., description="Total built-up area in square feet")
    footprint_acres: float = Field(..., description="Total built-up area converted to acres, for land ledger accounting")
    orientation: str = Field(..., description="Building orientation and reasoning for passive cooling/heating")
    materials: list[str] = Field(..., description="Primary construction materials, e.g. CSEB, bamboo, terracotta tiles")
    passive_design_features: list[str] = Field(..., description="Passive cooling/heating features, e.g. cross-ventilation, thermal mass walls, courtyard")
    disaster_resilience_notes: str = Field(..., description="How the design addresses regional natural disaster risk")
    construction_cost_inr: float = Field(..., description="Estimated total construction cost in rupees")
    maintenance_schedule: str = Field(..., description="Ongoing maintenance requirements and frequency")
    reasoning: str = Field(..., description="Brief explanation of design choices given site constraints and budget")


class EnergyPlan(BaseModel):
    energy_source: str = Field(..., description="Source of energy")
    energy_requirements: float = Field(..., description="Energy requirements in kWh per acre")
    energy_efficiency: float = Field(..., description="Energy efficiency in percentage")
    maintenance_schedule: str = Field(..., description="Maintenance schedule")


class PlannerOutput(BaseModel):
    water_plan: WaterPlan
    tree_plan: TreePlan
    housing_plan: HousingPlan
    energy_plan: EnergyPlan