"""
Экспорт продаж в Excel.
"""

from openpyxl import Workbook

from database import Database
from logger import logger


class ExcelExporter:

    def __init__(self):
        self.db = Database()

    def export(self, filename="sales_report.xlsx"):

        wb = Workbook()

        ws = wb.active

        ws.title = "Продажи"

        ws.append([
            "ID",
            "Order ID",
            "SKU",
            "Название",
            "Количество",
            "Цена",
            "Сумма",
            "Дата"
        ])

        sales = self.db.get_all_sales()

        for sale in sales:

            ws.append(sale[:8])

        wb.save(filename)

        logger.info(f"Excel сохранен: {filename}")

        return filename