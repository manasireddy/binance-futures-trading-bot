# Binance Futures Testnet Trading Bot

## 📌 Overview

This project is a simplified trading bot built in Python that interacts with Binance USDT-M Futures Testnet (Demo environment).

The application allows users to place MARKET and LIMIT orders using a command-line interface (CLI).  
It follows clean architecture principles with proper logging, validation, and exception handling.

---

## 🚀 Features

- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL

trading_bot/
│
├── bot/
│ ├── client.py # Binance client wrapper
│ ├── orders.py # Order placement logic
│ ├── validators.py # Input validation
│ ├── logging_config.py # Logging setup
│
├── cli.py # CLI entry point
├── requirements.txt
├── README.md
└── logs/


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository


---

git clone <your-repository-link>
cd trading_bot

### 2️⃣ Create Virtual Environment (Recommended)

python -m venv venv
venv\Scripts\activate


---

### 4️⃣ Create a `.env` File

Create a file named:


Add your Binance Futures Testnet (Demo) API credentials:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret_key


⚠ Important:
- Use API keys generated from Binance Futures Demo/Testnet
- Do NOT use production (mainnet) keys
- Ensure Futures permission is enabled

---

## 🖥 Usage Examples

### ✅ MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002


---

### ✅ LIMIT Order


---

## 📝 Logging

All API requests, responses, and errors are logged to:


The log file includes:

- Timestamp
- Log level
- Order request details
- Full API response
- Error messages (if any)

---

## ⚠️ Notes & Assumptions

- Minimum notional requirement (100 USDT) must be satisfied for Futures orders.
- Quantity precision depends on symbol rules.
- Demo/Testnet environment may show `NEW` status briefly for MARKET orders.
- IP restriction should be disabled during development.

---

## 🧪 Tested On

- Python 3.x
- Binance Futures Demo/Testnet

---

## 📌 Author

Mansi Reddy


