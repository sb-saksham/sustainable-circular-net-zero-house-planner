from pydantic import BaseModel, Field


class WaterPlan(BaseModel):
    water_source: str = Field(..., description="Source of water")
    irrigation_method: str = Field(..., description="Method of irrigation")
    water_requirements: float = Field(..., description="Water requirements in liters per acre")
    irrigation_schedule: str = Field(..., description="Irrigation schedule")


class TreePlan(BaseModel):
    tree_species: str = Field(..., description="Species of tree")
    planting_density: float = Field(..., description="Number of trees per acre")
    growth_rate: float = Field(..., description="Growth rate in cm per year")
    maintenance_schedule: str = Field(..., description="Maintenance schedule")


class HousingPlan(BaseModel):
    housing_type: str = Field(..., description="Type of housing")
    materials: str = Field(..., description="Materials used for housing")
    construction_cost: float = Field(..., description="Construction cost in rupees")
    maintenance_schedule: str = Field(..., description="Maintenance schedule")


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