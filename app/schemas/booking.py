from pydantic import BaseModel, ConfigDict, Field


class BookingCreate(BaseModel):
    trip_id: int
    seats: int = Field(gt=0)


class BookingResponse(BaseModel):
    id: int
    trip_id: int
    passenger_id: int
    seats: int
    amount_inr: float
    status: str

    model_config = ConfigDict(from_attributes=True)