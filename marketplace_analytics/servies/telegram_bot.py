"""
Работа с Telegram.
"""

import requests

from config import BOT_TOKEN, CHAT_ID
from logger import logger


class TelegramBot:

    def __init__(self):
        self.token = BOT_TOKEN
        self.chat_id = CHAT_ID
        self.url = f"https://api.telegram.org/bot{self.token}/sendMessage"

    def send_message(self, text: str) -> bool:
        """
        Отправка сообщения в Telegram.
        """

        try:

            response = requests.post(
                self.url,
                json={
                    "chat_id": self.chat_id,
                    "text": text
                },
                timeout=10
            )

            if response.ok:
                logger.info("Сообщение отправлено в Telegram.")
                return True

            logger.error(response.text)
            return False


        except Exception as e:

            import traceback

            traceback.print_exc()

            logger.error(e)

            return False