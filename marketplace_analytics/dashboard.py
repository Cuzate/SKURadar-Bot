import pandas as pd
import streamlit as st

from database import Database
from servies.analytics import Analytics

st.set_page_config(
    page_title="Marketplace Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Marketplace Analytics")

db = Database()
analytics = Analytics()

# -----------------------------
# Статистика
# -----------------------------

revenue = analytics.total_revenue()
orders = analytics.total_orders()
top_products = analytics.top_products()

products_count = len(top_products)
average = revenue / orders if orders else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "💰 Выручка",
    f"{revenue:,.0f} ₽"
)

col2.metric(
    "📦 Заказы",
    orders
)

col3.metric(
    "🏆 Товаров",
    products_count
)

col4.metric(
    "💵 Средний чек",
    f"{average:,.0f} ₽"
)

st.divider()

# -----------------------------
# Продажи
# -----------------------------

sales = db.get_all_sales()

columns = [
    "ID",
    "Order ID",
    "SKU",
    "Название",
    "Количество",
    "Цена",
    "Сумма",
    "Дата",
    "Создано"
]

df = pd.DataFrame(sales, columns=columns)

st.subheader("🛒 Продажи")

st.dataframe(
    df,
    width="stretch"
)

st.divider()

# -----------------------------
# График выручки
# -----------------------------

st.subheader("📈 Выручка по заказам")

if not df.empty:

    chart = df[["Order ID", "Сумма"]].copy()
    chart = chart.set_index("Order ID")

    st.bar_chart(chart)

else:

    st.info("Нет данных.")

st.divider()

# -----------------------------
# ТОП товаров
# -----------------------------

st.subheader("🏆 ТОП товаров")

if top_products:

    top_df = pd.DataFrame(
        top_products,
        columns=["Товар", "Количество"]
    )

    st.dataframe(
        top_df,
        width="stretch"
    )

    st.bar_chart(
        top_df.set_index("Товар")
    )

else:

    st.info("Нет данных.")

st.divider()

# -----------------------------
# Скачать Excel
# -----------------------------

try:

    with open("sales_report.xlsx", "rb") as file:

        st.download_button(
            label="📥 Скачать Excel",
            data=file,
            file_name="sales_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

except FileNotFoundError:

    st.warning("Сначала сформируйте Excel-отчет.")