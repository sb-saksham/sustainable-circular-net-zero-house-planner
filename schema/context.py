from pydantic import BaseModel, Field

from schema.input import PlannerInput

class PlannerContext(BaseModel):
    request_id: str = Field(..., description="Unique identifier for the request")
    # MCP inputs
    