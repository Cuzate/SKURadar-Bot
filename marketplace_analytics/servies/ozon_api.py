"""
Работа с Ozon Seller API.
"""

import requests

from logger import logger

class OzonAPI:

    def __init__(self, client_id, api_key):

        self.headers = {
            "Client-Id": client_id,
            "Api-Key": api_key,
            "Content-Type": "application/json"
        }

    # ---------------------------------

    def test_connection(self):
        """
        Проверка API Ozon.
        """

        url = "https://api-seller.ozon.ru/v1/description-category/tree"

        try:

            response = requests.post(
                url,
                headers=self.headers,
                json={
                    "language": "DEFAULT"
                },
                timeout=20
            )

            if response.status_code == 200:
                return True, "✅ API Ozon работает."

            elif response.status_code == 401:
                return False, "❌ Неверный Client ID или API Key."

            elif response.status_code == 403:
                return False, "❌ Нет доступа."


            elif response.status_code == 400:

                text = response.text.lower()

                if "client-id" in text:

                    return False, "❌ Client ID должен состоять только из цифр."


                elif "api" in text:

                    return False, "❌ Проверьте API Key."


                else:

                    return False, f"❌ Ошибка Ozon:\n{response.text}"

        except Exception as e:

            return False, f"❌ Ошибка соединения:\n{e}"

    # ---------------------------------

    def get_orders(self):
        """
        Получить список заказов Ozon.
        """

        url = "https://api-seller.ozon.ru/v3/posting/fbs/list"

        body = {
            "dir": "ASC",
            "filter": {
                "since": "2024-01-01T00:00:00Z",
                "to": "2030-01-01T00:00:00Z"
            },
            "limit": 1000,
            "offset": 0
        }

        try:

            response = requests.post(
                url,
                headers=self.headers,
                json=body,
                timeout=30
            )

            logger.info(f"OZON STATUS: {response.status_code}")
            logger.info(f"OZON RESPONSE: {response.text[:1000]}")

            if response.status_code == 200:

                data = response.json()

                return data.get("result", {}).get("postings", [])

            return []

        except Exception as e:

            logger.error(e)

            return []