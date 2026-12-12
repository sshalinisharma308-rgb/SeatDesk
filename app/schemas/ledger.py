from pydantic import BaseModel, ConfigDict

class LedgerCreate (BaseModel):
    booking_id: int
    user_id: int
    amount: float
    transaction_type: str
    status: str = "completed"

class LedgerResponse (BaseModel):
    id: int
    booking_id: int
    user_id: int
    amount: float
    transaction_type: str
    status: str

    model_config = ConfigDict(from_attributes=True)