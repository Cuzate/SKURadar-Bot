import matplotlib.pyplot as plt


class SalesChart:

    def create(self, data):

        dates = []
        sales = []

        for row in data:
            dates.append(row[0])
            sales.append(row[1])

        plt.figure(figsize=(10, 5))

        plt.plot(
            dates,
            sales,
            marker="o"
        )

        plt.title("Продажи по дням")

        plt.xlabel("Дата")

        plt.ylabel("Выручка (₽)")

        plt.grid(True)

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.tight_layout()

        filename = "sales_chart.png"

        plt.savefig(filename)

        plt.close()

        return filename