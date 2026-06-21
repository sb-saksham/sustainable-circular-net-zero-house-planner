from pydantic import BaseModel

class SiteData(BaseModel):
    elevation_m: float
    avg_temp_c: float
    rainfall_mm: float
    groundwater_level: str
    nearby_water_sources: list[str]
    soil_type: str
    land_use_classification: str | None = None
    setback_requirements_m: dict | None = None
    seismic_zone: str | None = None