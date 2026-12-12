from pydantic import BaseModel, ConfigDict

class RouteCreate(BaseModel):
    origin: str
    destination: str
    distance_km: float

class RouteResponse(BaseModel):
    id: int
    origin: str
    destination: str
    distance_km: float

    model_config = ConfigDict(from_attributes=True)
