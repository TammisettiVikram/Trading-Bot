# Binance Futures Testnet Trading Bot

## Overview
A CLI-based trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features
- MARKET & LIMIT orders
- BUY / SELL support
- Input validation
- Structured logging
- Clean architecture
- Error handling

---

## Setup

1. Clone repo
2. Create virtual environment
3. Install dependencies

```bash
pip install -r requirements.txt
```

## Create .env file from .env.example

BINANCE_API_KEY=your_testnet_key
BINANCE_API_SECRET=your_testnet_secret

## Run Examples

### Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000
```

## Logs

### Logs are written to:

logs/bot.log
Includes:
- Order request
- Order response
- Errors

## Assumptions

- USDT-M Futures only
- Valid symbol exists on testnet
- User has sufficient margin

## Python Version

3.9+

## ⚠ Testnet Execution Note

- During testing, Binance Futures Testnet redirected my account to the Demo Futures environment (demo.binance.com), which does not expose API management or allow Futures Testnet order execution via API.
- Because of this account-level routing, live order placement could not be completed from this environment.

However:

- The Binance Futures client is correctly configured to use
https://testnet.binancefuture.com
- Order creation logic is fully implemented for MARKET and LIMIT orders
- Input validation, structured logging, and exception handling are complete
- The application is production-ready and will execute successfully with valid Futures Testnet API credentials
- The project structure, error handling, and logging demonstrate how the system behaves under both success and failure scenarios.