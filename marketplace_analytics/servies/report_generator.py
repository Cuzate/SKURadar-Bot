"""
Формирование красивых отчетов.
"""


class ReportGenerator:

    @staticmethod
    def create_report(report):

        text = ""

        text += "📊 Marketplace Analytics\n"
        text += "━━━━━━━━━━━━━━━━━━\n\n"

        text += f"💰 Выручка: {report['revenue']:,.2f} ₽\n"
        text += f"📦 Заказов: {report['orders']}\n\n"

        text += "🏆 ТОП товаров\n"

        if report["products"]:

            for i, product in enumerate(report["products"], start=1):

                text += (
                    f"{i}. {product[0]} — "
                    f"{product[1]} шт.\n"
                )

        else:

            text += "Нет данных.\n"

        return text