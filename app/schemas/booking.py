from pydantic import BaseModel, ConfigDict,Field

class BookingCreate(BaseModel):
    
    trip_id: int
    passenger_id: int
    booking_seats: int
    total_amount: float
    status: str = "confirmed"

class BookingResponse(BaseModel):
    id: int
    trip_id: int
    passenger_id: int
    booking_seats: int = Field(validation_alias="seats")
    total_amount: float = Field(validation_alias="amount_inr")
    status: str 

    model_config = ConfigDict(from_attributes=True)
      