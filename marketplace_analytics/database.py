import sqlite3
from sqlite3 import Error

from config import DATABASE_NAME
from logger import logger


class Database:

    def __init__(self):
        self.connection = None
        self.connect()
        self.create_tables()

    # ------------------------------------------------

    def connect(self):

        try:

            self.connection = sqlite3.connect(
                DATABASE_NAME,
                check_same_thread=False
            )

            logger.info("Подключение к SQLite успешно")

        except Error as e:

            logger.error(e)

    # ------------------------------------------------

    def create_tables(self):

        cursor = self.connection.cursor()

        cursor.execute("""

        CREATE TABLE IF NOT EXISTS sales(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            order_id TEXT UNIQUE,

            marketplace TEXT,

            sku TEXT,

            product_name TEXT,

            quantity INTEGER,

            price REAL,

            total_price REAL,

            order_date TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )

        """)

        cursor.execute("""

        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            telegram_id TEXT UNIQUE,

            wb_api_key TEXT,
            wb_verified INTEGER DEFAULT 0,

            ozon_client_id TEXT,
            ozon_api_key TEXT,
            ozon_verified INTEGER DEFAULT 0,

            last_sync TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )

        """)

        self.connection.commit()

        logger.info("Таблицы созданы")

    # ------------------------------------------------
    # USERS
    # ------------------------------------------------

    def add_user(self, telegram_id):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            INSERT OR IGNORE INTO users(
                telegram_id
            )
            VALUES(?)
            """,
            (
                str(telegram_id),
            )
        )

        self.connection.commit()

    # ------------------------------------------------

    def get_user(self, telegram_id):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT

                telegram_id,

                wb_api_key,
                wb_verified,

                ozon_client_id,
                ozon_api_key,
                ozon_verified

            FROM users

            WHERE telegram_id=?
            """,
            (
                str(telegram_id),
            )
        )

        return cursor.fetchone()

    # ------------------------------------------------

    def update_wb_key(
            self,
            telegram_id,
            key
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            UPDATE users

            SET

                wb_api_key=?,
                wb_verified=0

            WHERE telegram_id=?
            """,
            (
                key,
                str(telegram_id)
            )
        )

        self.connection.commit()

    # ------------------------------------------------

    def update_ozon_key(
            self,
            telegram_id,
            client_id,
            key
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            UPDATE users

            SET

                ozon_client_id=?,
                ozon_api_key=?,
                ozon_verified=0

            WHERE telegram_id=?
            """,
            (
                client_id,
                key,
                str(telegram_id)
            )
        )

        self.connection.commit()

    # ------------------------------------------------

    def verify_wb(self, telegram_id):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            UPDATE users

            SET wb_verified=1

            WHERE telegram_id=?
            """,
            (
                str(telegram_id),
            )
        )

        self.connection.commit()

    # ------------------------------------------------

    def verify_ozon(self, telegram_id):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            UPDATE users

            SET ozon_verified=1

            WHERE telegram_id=?
            """,
            (
                str(telegram_id),
            )
        )

        self.connection.commit()

    # ------------------------------------------------

    def get_last_sync(self, telegram_id):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT last_sync

            FROM users

            WHERE telegram_id=?
            """,
            (
                str(telegram_id),
            )
        )

        row = cursor.fetchone()

        if row:
            return row[0]

        return None

    # ------------------------------------------------

    def update_last_sync(
            self,
            telegram_id,
            sync_time
    ):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            UPDATE users

            SET last_sync=?

            WHERE telegram_id=?
            """,
            (
                sync_time,
                str(telegram_id)
            )
        )

        self.connection.commit()

    # ------------------------------------------------
    # SALES
    # ------------------------------------------------

    def add_sale(
            self,
            marketplace,
            order_id,
            sku,
            product_name,
            quantity,
            price,
            total_price,
            order_date
    ):

        cursor = self.connection.cursor()

        try:

            cursor.execute(
                """
                INSERT INTO sales(

                    order_id,
                    marketplace,
                    sku,
                    product_name,
                    quantity,
                    price,
                    total_price,
                    order_date

                )

                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    order_id,
                    marketplace,
                    sku,
                    product_name,
                    quantity,
                    price,
                    total_price,
                    order_date
                )
            )

            self.connection.commit()

            logger.info(f"Добавлен заказ {order_id}")

            return True

        except sqlite3.IntegrityError:

            logger.info(f"Заказ {order_id} уже существует")

            return False



    # ------------------------------------------------

    def get_all_sales(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT *

            FROM sales

            ORDER BY order_date DESC
            """
        )

        return cursor.fetchall()

    # ------------------------------------------------

    def get_sales_count(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT COUNT(*)

            FROM sales
            """
        )

        return cursor.fetchone()[0]

    # ------------------------------------------------

    def clear_database(self):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            DELETE FROM sales
            """
        )

        self.connection.commit()

        logger.warning("База очищена")

    # ------------------------------------------------

    def add_test_sales(self):

        for i in range(1, 13):

            self.add_sale(

                marketplace="WB",

                order_id=f"TEST{i}",

                sku=f"100{i}",

                product_name=f"Тестовый товар {i % 3 + 1}",

                quantity=1,

                price=1000 + i * 100,

                total_price=1000 + i * 100,

                order_date=f"2026-07-{i:02d}"

            )

    # ------------------------------------------------

    def get_statistics_marketplace(self, marketplace):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT
                COUNT(*),
                COALESCE(SUM(total_price), 0)

            FROM sales

            WHERE marketplace=?
            """,
            (marketplace,)
        )

        orders, revenue = cursor.fetchone()

        average = revenue / orders if orders else 0

        return {
            "orders": orders,
            "revenue": revenue,
            "average": round(average, 2)
        }

    def get_last_sales(self, limit=10):

        cursor = self.connection.cursor()

        cursor.execute(
            """
            SELECT

                marketplace,
                order_id,
                product_name,
                price,
                total_price,
                order_date

            FROM sales

            ORDER BY order_date DESC

            LIMIT ?
            """,
            (limit,)
        )

        return cursor.fetchall()

    def get_sales_by_day(self):

        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT
                substr(order_date, 1, 10),
                SUM(total_price)

            FROM sales

            GROUP BY substr(order_date, 1, 10)

            ORDER BY substr(order_date, 1, 10)
        """)

        return cursor.fetchall()

    def get_top_products(self):

        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT
                product_name,
                COUNT(*)
            FROM sales
            GROUP BY product_name
            ORDER BY COUNT(*) DESC
            LIMIT 3
        """)

        return cursor.fetchall()

    def close(self):

        if self.connection:

            self.connection.close()

            logger.info("SQLite закрыта")