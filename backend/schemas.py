from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TransactionCreate(BaseModel):
    amount: float
    location: str
    timestamp: datetime
    category: str

class TransactionResponse(BaseModel):
    id: int
    amount: float
    location: str
    timestamp: datetime
    category: str
    is_flagged_rule: bool
    is_anomaly_ml: bool
    risk_summary: Optional[str] = None

    class Config:
        from_attributes = True
