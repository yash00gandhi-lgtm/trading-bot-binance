🚀 Binance Futures Trading Bot (Testnet)

A clean and modular Python CLI application to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

---

 🔥 Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY / SELL
- CLI-based input (argparse)
- Input validation
- Logging (requests, responses, errors)
- Proper error handling
- Clean and modular structure

---

 🧱 Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── .env
├── app.log
├── requirements.txt
└── README.md

---

 ⚙️ Setup

1. Clone the repository

git clone https://github.com/yash00gandhi-lgtm/trading-bot-binance.git
cd trading_bot

2. Create virtual environment

python -m venv venv
.\venv\Scripts\activate

3. Install dependencies

pip install -r requirements.txt

---

 🔑 Environment Variables

Create a `.env` file and add:

API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
BASE_URL=https://testnet.binancefuture.com

---

 ▶️ Usage

MARKET Order:

python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01

LIMIT Order:

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 60000

---

 📊 Sample Output

===== Order Summary =====
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.01

===== Order Success =====
Order ID     : 123456
Status       : FILLED
Executed Qty : 0.01
Avg Price    : 59950

---

 📁 Logs

Logs are stored in:

app.log

Includes:
- API request details
- API responses
- Errors

---

 ⚠️ Important Notes

- Uses Binance Futures Testnet
- Dummy API keys will fail (handled properly)
- Real API keys required for successful orders

---

 🚀 Future Improvements

- Stop-Loss / Take-Profit orders
- Strategy-based trading (RSI / MACD)
- Web dashboard
- Docker support

---

## 👨‍💻 Author

Yash Gandhi
