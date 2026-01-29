
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import get_db
from typing import List

router = APIRouter()

@router.get("/prices/", response_model=List[schemas.PriceRecord])
def get_all_prices(
    ticker: str = Query(..., description="Например: btc_usd или eth_usd"),
    db: Session = Depends(get_db)
):
    return crud.get_prices_by_ticker(db, ticker)

@router.get("/prices/latest/", response_model=schemas.PriceRecord)
def get_latest_price(
    ticker: str = Query(...),
    db: Session = Depends(get_db)
):
    return crud.get_latest_price_by_ticker(db, ticker)

@router.get("/prices/by-date/", response_model=List[schemas.PriceRecord])
def get_prices_by_date(
    ticker: str = Query(...),
    start: int = Query(..., description="UNIX timestamp (seconds)"),
    end: int = Query(..., description="UNIX timestamp (seconds)"),
    db: Session = Depends(get_db)
):
    return crud.get_prices_by_ticker_and_date_range(db, ticker, start, end)