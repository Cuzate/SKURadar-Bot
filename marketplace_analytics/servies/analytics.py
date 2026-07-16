"""
Аналитика продаж.
"""

from database import Database
from logger import logger


class Analytics:

    def __init__(self):
        self.db = Database()

    def total_revenue(self):
        """
        Общая выручка.
        """

        cursor = self.db.connection.cursor()

        cursor.execute("""
            SELECT SUM(total_price)
            FROM sales
        """)

        result = cursor.fetchone()[0]

        return result if result else 0

    def total_orders(self):
        """
        Количество заказов.
        """

        cursor = self.db.connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM sales
        """)

        return cursor.fetchone()[0]

    def top_products(self, limit=5):
        """
        Самые продаваемые товары.
        """

        cursor = self.db.connection.cursor()

        cursor.execute("""
            SELECT
                product_name,
                SUM(quantity) AS qty
            FROM sales
            GROUP BY product_name
            ORDER BY qty DESC
            LIMIT ?
        """, (limit,))

        return cursor.fetchall()

    def report(self):
        """
        Полный отчет.
        """

        revenue = self.total_revenue()
        orders = self.total_orders()
        products = self.top_products()

        logger.info("Отчет сформирован.")

        return {
            "revenue": revenue,
            "orders": orders,
            "products": products
        }

    def get_statistics(self):
        wb = self.db.get_statistics_marketplace("WB")

        ozon = self.db.get_statistics_marketplace("OZON")

        top_products = self.db.get_top_products()

        return {

            "top_products": top_products,

            "wb": wb,

            "ozon": ozon,

            "total": {

                "orders": wb["orders"] + ozon["orders"],

                "revenue": wb["revenue"] + ozon["revenue"],

                "average": round(
                    (wb["revenue"] + ozon["revenue"]) /
                    max(wb["orders"] + ozon["orders"], 1),
                    2
                )

            }

        }