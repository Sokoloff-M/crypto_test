# tasks/price_tasks.py
from celery import shared_task
from app.clients.deribit import DeribitClient
from app.database import SessionLocal
from app.models import PriceRecord
import time

@shared_task
def fetch_and_store_prices():
    client = DeribitClient(use_testnet=True)  # или False для продакшена
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    tickers = ["btc_usd", "eth_usd"]
    db = SessionLocal()

    try:
        for ticker in tickers:
            price = loop.run_until_complete(client.get_index_price(ticker))
            if price is not None:
                record = PriceRecord(
                    ticker=ticker,
                    price=price,
                    timestamp=int(time.time())  # seconds
                )
                db.add(record)
        db.commit()
    except Exception as e:
        db.rollback()
        print(f"Ошибка при сохранении цен: {e}")
    finally:
        db.close()
        loop.close()