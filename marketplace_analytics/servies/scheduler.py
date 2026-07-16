"""
Автоматический запуск аналитики.
"""

import time

from config import CHECK_INTERVAL
from logger import logger

from servies.analytics import Analytics
from servies.telegram_bot import TelegramBot
from servies.report_generator import ReportGenerator


class Scheduler:

    def __init__(self):

        self.analytics = Analytics()
        self.bot = TelegramBot()

    def run(self):

        logger.info("Планировщик запущен.")

        while True:

            try:

                report = self.analytics.report()

                message = ReportGenerator.create_report(report)

                self.bot.send_message(message)

                logger.info("Отчет отправлен.")

            except Exception as e:

                logger.error(e)

            logger.info(
                f"Следующая проверка через {CHECK_INTERVAL} секунд."
            )

            time.sleep(CHECK_INTERVAL)