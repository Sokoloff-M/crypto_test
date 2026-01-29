# app/schemas.py
from pydantic import BaseModel
from typing import Optional

class PriceRecord(BaseModel):
    id: int
    ticker: str
    price: float
    timestamp: int

    class Config:
        from_attributes = True