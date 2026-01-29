# core/celery_app.py
from celery import Celery
from core.config import settings

celery_app = Celery(
    "price_tracker",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    beat_schedule={
        "fetch-btc-eth-prices-every-minute": {
            "task": "tasks.price_tasks.fetch_and_store_prices",
            "schedule": 60.0,  # секунды
        },
    },
)