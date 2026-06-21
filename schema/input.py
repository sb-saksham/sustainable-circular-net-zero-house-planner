from pydantic import BaseModel, Field


class PlannerInput(BaseModel):
    state: str = Field(..., description="State where the farm is located")
    city : str = Field(..., description="City where the farm is located")
    district: str = Field(..., description="District where the farm is located")
    land_area: float = Field(..., description="Land area in acres")
    soil: str = Field(..., description="Type of soil")
    rainfall: float = Field(..., description="Annual rainfall in mm")
    budget: float = Field(..., description="Budget in rupees")
    goals: list[str] = Field(..., description="List of goals")