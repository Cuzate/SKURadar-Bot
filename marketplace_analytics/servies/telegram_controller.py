"""
Telegram управление ботом.
"""

from telegram import (
    Update,
    ReplyKeyboardMarkup,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

from logger import logger

from servies.ozon_api import OzonAPI

from chart.sales_chart import SalesChart


from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from telegram.ext import CallbackQueryHandler

from config import BOT_TOKEN, DEBUG, MAINTENANCE_MODE

from datetime import datetime, timedelta

from servies.wb_api import WildberriesAPI

from datetime import datetime, timezone

from datetime import datetime

from servies.analytics import Analytics
from servies.report_generator import ReportGenerator
from servies.excel_export import ExcelExporter
from database import Database

class TelegramController:

    def __init__(self):

        self.analytics = Analytics()

        self.db = Database()

        self.waiting_for = {}

    async def callback_buttons(self, update: Update, context: ContextTypes.DEFAULT_TYPE):

        query = update.callback_query

        await query.answer()

        if query.data == "top_products":

            top = self.db.get_top_products()

            medals = ["🥇", "🥈", "🥉"]

            message = "🏆 ТОП товаров\n\n"

            for i, product in enumerate(top):
                message += (
                    f"{medals[i]} {product[0]}\n"
                    f"📦 Продаж: {product[1]}\n\n"
                )

            await query.message.reply_text(message)


        elif query.data == "support":

            keyboard = [
                [
                    InlineKeyboardButton(
                        "💬 Telegram",
                        url="https://t.me/SKURadarSupport_BOT"
                    )
                ],
                [
                    InlineKeyboardButton(
                        "📧 Email",
                        callback_data="support_email"
                    )
                ]
            ]

            await query.message.reply_text(
                "💬 Вот наши контакты для связи:",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )


        elif query.data == "support_email":

            await query.message.reply_text(
                "📧 Почта поддержки\n\nSKURadarSupport_BOT@proton.me"
            )


        elif query.data == "sales_chart":

            data = self.db.get_sales_by_day()

            chart = SalesChart()

            image = chart.create(data)

            await query.message.reply_photo(
                photo=open(image, "rb")
            )


    async def main_menu(self, update):

        keyboard = [

            [
                "📊 Отчет",
                "📦 Продажи"
            ],

            [
                "📥 Excel",
                "🔄 Обновить"
            ],

            [
                "⚙️ Настройки"
            ],

            [
                "👤 Профиль"
            ]

        ]

        if DEBUG:
            keyboard.append(
                ["🧪 Тестовые заказы"]
            )


        markup = ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )


        await update.message.reply_text(
            "🤖 Marketplace Analytics\n\nГлавное меню:",
            reply_markup=markup
        )

    async def start(
            self,
            update: Update,
            context: ContextTypes.DEFAULT_TYPE
    ):

        user_id = update.message.chat.id

        if MAINTENANCE_MODE and update.effective_user.username != "cuzate":
            await update.message.reply_text(
                "🛠 Бот временно находится на техническом обслуживании."
            )
            return

        self.db.add_user(user_id)

        if DEBUG:
            self.db.verify_wb(user_id)
            self.db.verify_ozon(user_id)

        await self.main_menu(update)



    async def buttons(
            self,
            update: Update,
            context: ContextTypes.DEFAULT_TYPE
    ):


        text = update.message.text


        user_id = update.message.chat.id

        if MAINTENANCE_MODE and update.effective_user.username != "cuzate":
            await update.message.reply_text(
                "🛠 Бот временно находится на техническом обслуживании.\n\n"
                "Пожалуйста, попробуйте позже."
            )
            return


        # ----------------------
        # Проверяем ожидание ввода
        # ----------------------

        # ----------------------
        # Проверяем ожидание ввода
        # ----------------------

        if user_id in self.waiting_for:

            action = self.waiting_for[user_id]

            if action == "wb_key":

                self.db.update_wb_key(
                    user_id,
                    text
                )

                if DEBUG:

                    self.db.verify_wb(user_id)

                    await update.message.reply_text(
                        "🟡 DEBUG: Wildberries API сохранён автоматически."
                    )

                else:

                    wb = WildberriesAPI(text)

                    success, message = wb.test_connection()

                    if success:
                        self.db.verify_wb(user_id)

                    await update.message.reply_text(message)

                del self.waiting_for[user_id]

                return



            elif action == "ozon_client_id":

                self.waiting_for[user_id] = {
                    "step": "ozon_api_key",
                    "client_id": text
                }

                await update.message.reply_text(

                    "🔵 Теперь введите Ozon API Key:"

                )

                return




            elif isinstance(action, dict) and action.get("step") == "ozon_api_key":

                self.db.update_ozon_key(

                    user_id,

                    action["client_id"],

                    text

                )

                if DEBUG:

                    self.db.verify_ozon(user_id)

                    await update.message.reply_text(

                        "🟡 DEBUG: Ozon API сохранён автоматически."

                    )


                else:

                    ozon = OzonAPI(

                        action["client_id"],

                        text

                    )

                    success, message = ozon.test_connection()

                    if success:
                        self.db.verify_ozon(user_id)

                    await update.message.reply_text(message)

                del self.waiting_for[user_id]

                return




        elif text == "📊 Отчет":

            stats = self.analytics.get_statistics()

            keyboard = [
                [
                    InlineKeyboardButton(
                        "🏆 Топ товаров",
                        callback_data="top_products"
                    )
                ],
                [
                    InlineKeyboardButton(
                        "📈 Продажи по дням",
                        callback_data="sales_chart"
                    )
                ]
            ]

            reply_markup = InlineKeyboardMarkup(keyboard)

            await update.message.reply_text(

                f"""

        📊 Отчет


        🟣 Wildberries


        💰 Выручка: {stats['wb']['revenue']:.2f} ₽

        📦 Заказов: {stats['wb']['orders']}

        💳 Средний чек: {stats['wb']['average']:.2f} ₽


        🔵 Ozon


        💰 Выручка: {stats['ozon']['revenue']:.2f} ₽

        📦 Заказов: {stats['ozon']['orders']}

        💳 Средний чек: {stats['ozon']['average']:.2f} ₽


        ━━━━━━━━━━━━━━


        📈 Итого


        💰 Выручка: {stats['total']['revenue']:.2f} ₽

        📦 Заказов: {stats['total']['orders']}

        💳 Средний чек: {stats['total']['average']:.2f} ₽

                """,

                reply_markup=reply_markup

            )

        elif text == "👤 Профиль":

            user = self.db.get_user(user_id)

            telegram_id, wb_key, wb_verified, ozon_client, ozon_key, ozon_verified = user

            stats = self.analytics.get_statistics()

            wb_status = "✅ Подключен" if wb_verified else "❌ Не подключен"
            ozon_status = "✅ Подключен" if ozon_verified else "❌ Не подключен"

            last_sync = self.db.get_last_sync(user_id)

            if not last_sync:
                last_sync = "Никогда"

            keyboard = [
                [
                    InlineKeyboardButton(
                        "💬 Наша тех. поддержка",
                        callback_data="support"
                    )
                ]
            ]

            reply_markup = InlineKeyboardMarkup(keyboard)

            await update.message.reply_text(

                f"""
            👤 Профиль

            🟣 Wildberries
            {wb_status}

            📦 Заказов: {stats['wb']['orders']}
            💰 Выручка: {stats['wb']['revenue']:.2f} ₽
            💳 Средний чек: {stats['wb']['average']:.2f} ₽

            🔵 Ozon
            {ozon_status}

            📦 Заказов: {stats['ozon']['orders']}
            💰 Выручка: {stats['ozon']['revenue']:.2f} ₽
            💳 Средний чек: {stats['ozon']['average']:.2f} ₽

            🕒 Последняя синхронизация:
            {last_sync}
            """,

                reply_markup=reply_markup

            )



        elif text == "📦 Продажи":

            sales = self.db.get_last_sales()

            if not sales:
                await update.message.reply_text(

                    "📦 Продаж пока нет."

                )

                return

            message = "📦 Последние продажи\n\n"

            for marketplace, order_id, product, price, total, date in sales:
                icon = "🟣" if marketplace == "WB" else "🔵"

                message += (

                    f"{icon} {marketplace}\n"


                    f"📦 {product}\n"


                    f"🆔 {order_id}\n"


                    f"💰 {total:.2f} ₽\n"


                    f"📅 {date[:10]}\n"


                    "──────────────\n"

                )

            await update.message.reply_text(message)


        elif text == "🧪 Тестовые заказы" and DEBUG:

            if DEBUG:
                self.db.add_test_sales()

            await update.message.reply_text(
                "✅ Добавлено 12 тестовых заказов."
            )


        elif text == "📥 Excel":


            exporter = ExcelExporter()

            filename = exporter.export()


            await update.message.reply_document(

                document=open(
                    filename,
                    "rb"
                ),

                filename=filename,

                caption="📊 Отчет Excel"

            )



        elif text == "🔄 Обновить":

            user = self.db.get_user(user_id)

            if not user:
                await update.message.reply_text(

                    "❌ Пользователь не найден."

                )

                return

            telegram_id, wb_key, wb_verified, ozon_client, ozon_key, ozon_verified = user

            wb_new = 0

            wb_total = 0

            ozon_new = 0

            ozon_total = 0

            # ---------- Wildberries ----------

            if wb_verified:

                wb = WildberriesAPI(wb_key)

                last_sync = self.db.get_last_sync(user_id)

                if not last_sync:
                    last_sync = (

                            datetime.now() - timedelta(days=30)

                    ).strftime("%Y-%m-%dT%H:%M:%S")

                orders = wb.get_orders(last_sync)

                wb_total = len(orders)

                for order in orders:

                    try:

                        if self.db.add_sale(

                                "WB",

                                order.get("srid", ""),

                                str(order.get("nmId", "")),

                                order.get("subject", ""),

                                1,

                                order.get("finishedPrice", 0),

                                order.get("finishedPrice", 0),

                                order.get("date", "")

                        ):

                            wb_new += 1


                    except Exception as e:

                        logger.error((f"Ошибка: {e}"))

            # ---------- Ozon ----------

            if ozon_verified:

                ozon = OzonAPI(

                    ozon_client,

                    ozon_key

                )

                postings = ozon.get_orders()

                ozon_total = len(postings)

                for posting in postings:

                    try:

                        products = posting.get("products", [])

                        if not products:
                            continue

                        product = products[0]

                        if self.db.add_sale(

                                posting.get("posting_number", ""),

                                str(product.get("offer_id", "")),

                                product.get("name", ""),

                                product.get("quantity", 1),

                                product.get("price", 0),

                                product.get("price", 0),

                                posting.get("created_at", "")

                        ):
                            ozon_new += 1


                    except Exception as e:

                        logger.error(e)

            self.db.update_last_sync(

                user_id,

                datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

            )

            await update.message.reply_text(

                f"""✅ Синхронизация завершена


        🟣 Wildberries

        Получено: {wb_total}

        Добавлено: {wb_new}


        🔵 Ozon

        Получено: {ozon_total}

        Добавлено: {ozon_new}

        """

            )



        elif text == "⚙️ Настройки":

            keyboard = [

                ["🟣 Wildberries API"],

                ["🟣 Проверить WB API"],

                ["🔵 Ozon API"],

                ["🔵 Проверить Ozon API"],

                ["👤 Профиль"],

                ["⬅️ Назад"]

            ]

            markup = ReplyKeyboardMarkup(

                keyboard,

                resize_keyboard=True

            )


            await update.message.reply_text(

                "⚙️ Настройки продавца\n\nВыберите действие:",

                reply_markup=markup

            )





        elif text == "🟣 Wildberries API":

            user_id = update.message.chat.id

            self.waiting_for[user_id] = "wb_key"

            await update.message.reply_text(

                "🟣 Wildberries\n\n"


                "Введите API ключ:"

            )





        elif text == "🟣 Проверить WB API":

            user = self.db.get_user(user_id)

            if not user:
                await update.message.reply_text("❌ Пользователь не найден.")

                return

            elif text == "🟣 Проверить WB API":

                user = self.db.get_user(user_id)

                if not user:
                    await update.message.reply_text("❌ Пользователь не найден.")
                    return

                wb_key = user[1]

                if not wb_key:
                    await update.message.reply_text("❌ Сначала сохраните API ключ.")
                    return

                await update.message.reply_text("🔄 Проверяю API Wildberries...")

                wb = WildberriesAPI(wb_key)

                ok, message = wb.test_connection()

                if ok:
                    self.db.verify_wb(user_id)

                await update.message.reply_text(message)


        elif text == "🔵 Проверить Ozon API":

            user = self.db.get_user(user_id)

            if not user:
                await update.message.reply_text(
                    "❌ Пользователь не найден."
                )
                return

            client_id = user[3]
            api_key = user[4]

            if not client_id or not api_key:
                await update.message.reply_text(
                    "❌ Сначала сохраните Client ID и API Key."
                )
                return

            await update.message.reply_text(
                "🔄 Проверяю API Ozon..."
            )

            ozon = OzonAPI(client_id, api_key)

            ok, message = ozon.test_connection()

            if ok:
                self.db.verify_ozon(user_id)

            await update.message.reply_text(message)



        elif text == "🔵 Ozon API":

            user_id = update.message.chat.id

            self.waiting_for[user_id] = "ozon_client_id"

            await update.message.reply_text(

                "🔵 Ozon\n\n"

                "Введите Client ID:"

            )



        elif text == "🔵 Проверить Ozon API":

            user = self.db.get_user(user_id)

            if not user:
                await update.message.reply_text(
                    "❌ Пользователь не найден."
                )

                return

            client_id = user[3]
            api_key = user[4]

            if not client_id or not api_key:
                await update.message.reply_text(
                    "❌ Сначала сохраните Client ID и API Key Ozon."
                )

                return

            await update.message.reply_text(
                "🔄 Проверяю API Ozon..."
            )

            ozon = OzonAPI(
                client_id,
                api_key
            )

            ok, message = ozon.test_connection()
            if ok:
                self.db.verify_ozon(user_id)

            await update.message.reply_text(
                message
            )




        elif text == "⬅️ Назад":

            await self.main_menu(update)

    async def error_handler(self, update, context):

        logger.error(
            "Произошла ошибка",
            exc_info=context.error
        )


    def run(self):


        app = Application.builder() \
            .token(BOT_TOKEN) \
            .build()



        app.add_handler(

            CommandHandler(
                "start",
                self.start
            )

        )



        app.add_handler(

            MessageHandler(
                filters.TEXT,
                self.buttons
            )

        )

        app.add_handler(

            CallbackQueryHandler(
                self.callback_buttons
            )

        )

        app.add_error_handler(
            self.error_handler
        )



        logger.info("✅Telegram бот запущен")
        if DEBUG:
            logger.info("✅ DEBUG MODE")
        else:
            logger.info("✅ PRODUCTION MODE")


        app.run_polling()