from pydantic import BaseModel, ConfigDict

class TripCreate(BaseModel):
    route_id: int
    driver_id: int
    departure_time: str
    total_seats: int
    price: float

class TripResponse(BaseModel):
    id: int
    route_id: int
    driver_id: int
    departure_time: str
    total_seats: int
    available_seats: int
    price: float

    model_config = ConfigDict(from_attributes=True)
