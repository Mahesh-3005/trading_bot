# Binance Futures Trading Bot (Testnet)

## 📌 Overview

This is a simple Python-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

---

## ⚙️ Setup Instructions

1. Clone the repository
2. Install dependencies:

```
pip install -r requirements.txt
```

3. Add your API keys in `client.py`

4. Ensure you are using Binance Futures Testnet:
   https://testnet.binancefuture.com

---

## ▶️ How to Run

### MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 60000
```

### SELL Order

```
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

## 📊 Output Includes

* Order Request Summary
* Order ID
* Status
* Executed Quantity
* Average Price

---

## 📝 Logging

All API requests, responses, and errors are logged in:

```
bot.log
```

---

## ⚠️ Important Notes

* This project uses Binance Futures Testnet (no real money involved)
* Minimum order value must be ≥ 50 USDT
* Limit orders must be within Binance price range filters

---

## 🏗️ Project Structure

```
trading_bot/
├── cli.py
├── requirements.txt
├── README.md
└── bot/
    ├── client.py
    ├── orders.py
    ├── validators.py
    └── logging_config.py
```

---

## ✅ Features Implemented

* MARKET & LIMIT orders
* BUY & SELL support
* CLI input handling
* Logging system
* Input validation
* Error handling

---
