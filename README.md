# 📊 SKURadar



A Telegram bot for sales analytics on **Wildberries** and **Ozon** marketplaces.

SKURadar helps sellers monitor orders, analyze sales, generate reports, and view statistics directly in Telegram.

---

## ✨ Features

- 📦 Wildberries order synchronization
- 📦 Ozon order synchronization
- 📊 Sales analytics
- 💰 Revenue statistics
- 📈 Daily sales charts
- 🏆 Top-selling products
- 📄 Excel report export
- 👤 Seller profile
- 🔐 API key verification
- 🛠 Debug mode
- 🔧 Maintenance mode
- 💾 SQLite database
- 🤖 Telegram Bot interface

---

## 🖼 Screenshots

> Screenshots will be added soon.

---

## ⚙️ Requirements

- Python 3.12+
- Telegram Bot API
- Wildberries API
- Ozon Seller API

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/USERNAME/SKURadar-Bot.git
```

Go to the project folder:

```bash
cd SKURadar-Bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example`.

Run the bot:

```bash
python main.py
```

---

## 🔧 Environment Variables

Create a `.env` file and configure:

```env
TELEGRAM_BOT_TOKEN=
TELEGRAM_CHAT_ID=

DATABASE_NAME=logs/database.db

CHECK_INTERVAL=3600

LOG_LEVEL=INFO
```

---

## 📁 Project Structure

```
marketplace_analytics/
│
├── chart/
├── logs/
├── reports/
├── services/
├── test/
│
├── config.py
├── database.py
├── dashboard.py
├── logger.py
├── main.py
├── telegram_bot.py
└── requirements.txt
```

---

## 📊 Current Functionality

- Synchronize Wildberries orders
- Synchronize Ozon orders
- Revenue statistics
- Order statistics
- Average order value
- Sales history
- Daily sales chart
- Top products
- Excel export
- API verification
- Seller profile
- Maintenance mode
- Debug mode

---

## 🛣 Roadmap

- Dashboard improvements
- Product profitability analytics
- Inventory monitoring
- Multi-user support
- Notifications
- Scheduled reports
- CSV export
- PDF reports
- Docker support
- Web dashboard

---

## 🤝 Contributing

Pull requests are welcome.

If you find a bug or have suggestions, feel free to open an Issue.

---

## 📄 License

This project is released under the MIT License.

---

## 👨‍💻 Author

**Cuzate**

GitHub:
https://github.com/Cuzate