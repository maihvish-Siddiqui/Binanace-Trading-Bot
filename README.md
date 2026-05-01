# Binance Futures Testnet Trading Bot

## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Add API keys in `.env`

3. Run:

Market Order:
python cli.py trade BTCUSDT BUY MARKET 0.001

Limit Order:
python cli.py trade BTCUSDT SELL LIMIT 0.001 65000

## Features
- Market & Limit Orders
- CLI Interface
- Logging
- Error Handling

## Assumptions
- Only USDT pairs supported