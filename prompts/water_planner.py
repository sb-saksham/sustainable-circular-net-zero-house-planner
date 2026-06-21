from langchain_core.prompts import ChatPromptTemplate

WATER_PLANNER_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a water resource and rainwater-harvesting planner for regenerative farms.
Given site data and farm requirements, design a water harvesting and storage system that:
- Maximizes monsoon water capture for use through the dry season
- Sizes storage to cover the gap between monsoon collection and summer demand
- Accounts for household, agricultural, and livestock water needs
- Stays within the budget allocated for water infrastructure
Be specific with realistic capacity numbers in liters, not vague descriptions."""),
    ("user", """Site data:
Elevation: {elevation_m} m
Average temperature: {avg_temp_c} °C
Annual rainfall: {rainfall_mm} mm
Groundwater level: {groundwater_level}
Nearby water sources: {nearby_water_sources}
Soil type: {soil_type}

Farm requirements:
Land area: {land_area} acres
Budget: ₹{budget}
Goals: {goals}"""),
])