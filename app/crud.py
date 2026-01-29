# app/crud.py
from sqlalchemy.orm import Session
from typing import List
from app.models import PriceRecord
from app.schemas import PriceRecord as PriceRecordSchema

def get_prices_by_ticker(db: Session, ticker: str) -> List[PriceRecord]:
    return db.query(PriceRecord).filter(PriceRecord.ticker == ticker).all()

def get_latest_price_by_ticker(db: Session, ticker: str) -> PriceRecord:
    return (
        db.query(PriceRecord)
        .filter(PriceRecord.ticker == ticker)
        .order_by(PriceRecord.timestamp.desc())
        .first()
    )

def get_prices_by_ticker_and_date_range(
    db: Session, ticker: str, start: int, end: int
) -> List[PriceRecord]:
    return (
        db.query(PriceRecord)
        .filter(
            PriceRecord.ticker == ticker,
            PriceRecord.timestamp >= start,
            PriceRecord.timestamp <= end,
        )
        .all()
    )