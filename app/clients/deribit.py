# app/clients/deribit.py
import aiohttp
import asyncio
from typing import Dict, Optional

DERIBIT_TEST_URL = "https://test.deribit.com/api/v2"
DERIBIT_PROD_URL = "https://www.deribit.com/api/v2"

class DeribitClient:
    def __init__(self, use_testnet: bool = False):
        self.base_url = DERIBIT_TEST_URL if use_testnet else DERIBIT_PROD_URL

    async def get_index_price(self, index_name: str) -> Optional[float]:
        """
        Получает текущую цену индекса (например, 'btc_usd', 'eth_usd').
        """
        url = f"{self.base_url}/public/get_index_price"
        params = {"index_name": index_name}

        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(url, params=params) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data["result"]["index_price"]
                    else:
                        print(f"Ошибка запроса: {resp.status} – {await resp.text()}")
                        return None
            except Exception as e:
                print(f"Исключение при запросе к Deribit: {e}")
                return None