"""
Работа с API маркетплейса.
"""

from typing import Any

import requests

from config import API_KEY, BASE_URL
from logger import logger


class MarketplaceAPI:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = {
            "Authorization": API_KEY,
            "Content-Type": "application/json"
        }

    def test_connection(self) -> bool:
        """
        Проверка соединения с API.
        """

        try:

            response = requests.get(
                self.base_url,
                headers=self.headers,
                timeout=10
            )

            logger.info(
                f"API ответил кодом {response.status_code}"
            )

            return response.ok

        except Exception as e:

            logger.error(e)

            return False

    def get(
        self,
        endpoint: str,
        params: dict | None = None
    ) -> Any:

        url = self.base_url + endpoint

        try:

            response = requests.get(
                url,
                headers=self.headers,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            logger.info(
                f"GET {endpoint}"
            )

            return response.json()

        except Exception as e:

            logger.error(e)

            return None

    def post(
        self,
        endpoint: str,
        data: dict
    ) -> Any:

        url = self.base_url + endpoint

        try:

            response = requests.post(
                url,
                headers=self.headers,
                json=data,
                timeout=30
            )

            response.raise_for_status()

            logger.info(
                f"POST {endpoint}"
            )

            return response.json()

        except Exception as e:

            logger.error(e)

            return None