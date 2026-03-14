# Binance Futures Testnet Trading Bot

## Overview

This project is a **Python-based CLI trading bot** that interacts with the **Binance Futures Testnet (USDT-M)**.
It allows users to place **MARKET and LIMIT orders** using a command-line interface while providing proper logging, validation, and error handling.

The application is designed with a **modular architecture** separating the API client, order logic, validation, logging, and CLI interface.

---

## Features

* Place **MARKET orders**
* Place **LIMIT orders**
* Supports both **BUY and SELL**
* Command Line Interface using **argparse**
* Input validation for order parameters
* Structured logging of API requests and responses
* Exception handling for API and runtime errors

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging configuration
│
├── logs/
│   └── trading_bot.log    # Log file
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
├── .env                   # API credentials (not committed)
└── .gitignore
```

---

## Setup Instructions

### 1. Clone the Repository

```
git clone https://github.com/msivaprasanth/trading-bot-binance-testnet.git
cd trading_bot
```

---

### 2. Create Virtual Environment (Optional but Recommended)

```
python -m venv venv
```

Activate it:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

### 4. Configure API Credentials

Create a `.env` file in the project root:

```
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

These credentials should be generated from the **Binance Futures Testnet**.

Testnet URL used by the application:

```
https://testnet.binancefuture.com
```

---

## Running the Application

### Market Order

Example:

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.1
```

Example output:

```
========== ORDER REQUEST ==========
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.1

========== ORDER RESPONSE ==========
Order ID: 12345678
Status: FILLED
Executed Qty: 0.1
Average Price: 67000
```

---

### Limit Order

Example:

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.1 --price 70000
```

Example output:

```
========== ORDER REQUEST ==========
Symbol: BTCUSDT
Side: SELL
Type: LIMIT
Quantity: 0.1
Price: 70000

========== ORDER RESPONSE ==========
Order ID: 98765432
Status: NEW
Executed Qty: 0
Average Price: 0
```

---

## Logging

All API requests, responses, and errors are logged to:

```
logs/trading_bot.log
```

Example log entry:

```
2026-03-14 16:52:21 INFO Placing MARKET order BTCUSDT BUY qty=0.1
2026-03-14 16:52:22 INFO Order response {...}
```

---

## Error Handling

The application handles:

* Invalid CLI inputs
* Binance API exceptions
* Network or unexpected runtime errors

Errors are printed to the CLI and recorded in the log file.

---

## Assumptions

* Binance Futures Testnet account is already created.
* API keys are generated from the Testnet environment.
* The user has testnet funds available for trading.

---

## Dependencies

```
python-binance
python-dotenv
requests
```

--- 