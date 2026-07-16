"""
Работа с Wildberries API.
"""
from config import DEBUG

import requests

from logger import logger

class WildberriesAPI:

    def __init__(self, api_key):

        self.api_key = api_key

        self.headers = {
            "Authorization": api_key
        }

    # ---------------------------------

    def test_connection(self):
        """
        Проверка API ключа.
        """

        url = "https://statistics-api.wildberries.ru/api/v1/supplier/orders"

        try:

            response = requests.get(
                url,
                headers=self.headers,
                params={
                    "dateFrom": "2024-01-01"
                },
                timeout=20
            )

            if response.status_code == 200:
                return True, "✅ API Wildberries работает."

            elif response.status_code == 401:
                return False, "❌ Неверный API ключ."

            elif response.status_code == 403:
                return False, "❌ Нет доступа."

            else:
                return False, f"❌ Ошибка {response.status_code}"

        except Exception as e:

            return False, f"❌ Ошибка соединения:\n{e}"

        # ---------------------------------

    # ---------------------------------

    def get_orders(self, date_from="2024-01-01"):
        """
        Получить список заказов.
        """

        url = "https://statistics-api.wildberries.ru/api/v1/supplier/orders"

        try:

            response = requests.get(
                url,
                headers=self.headers,
                params={
                    "dateFrom": date_from
                },
                timeout=30
            )
            if DEBUG:
                logger.info(f"STATUS: {response.status_code}")
                logger.info(f"RESPONSE: {response.text[:1000]}")

            if response.status_code == 200:
                data = response.json()
                logger.info(f"Получено заказов: {len(data)}")
                return data

            return []

        except Exception as e:

            print("Ошибка:", e)

            return []