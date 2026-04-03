from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class RecordCreate(BaseModel):
    amount: float
    type: str  # income / expense
    category: str
    date: datetime
    notes: Optional[str] = None


class RecordUpdate(BaseModel):
    amount: Optional[float]
    type: Optional[str]
    category: Optional[str]
    date: Optional[datetime]
    notes: Optional[str]