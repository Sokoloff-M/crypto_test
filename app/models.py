# app/models.py
from sqlalchemy import Column, Integer, String, Float, BigInteger
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class PriceRecord(Base):
    __tablename__ = "price_records"

    id = Column(Integer, primary_key=True, index=True)
    ticker = Column(String, index=True)           # "btc_usd", "eth_usd"
    price = Column(Float, nullable=False)
    timestamp = Column(BigInteger, nullable=False) # UNIX timestamp (ms)