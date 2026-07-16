import matplotlib.pyplot as plt


class SalesChart:

    def create(self, data):

        dates = []
        revenue = []

        for day, money in data:
            dates.append(day)
            revenue.append(money)

        plt.figure(figsize=(8,4))

        plt.plot(dates, revenue, marker="o")

        plt.title("Продажи по дням")

        plt.xlabel("Дата")

        plt.ylabel("Выручка")

        plt.grid()

        plt.tight_layout()

        plt.savefig("sales_chart.png")

        plt.close()

        return "sales_chart.png"