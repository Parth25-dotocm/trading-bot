# Trading Bot

## Setup
pip install -r requirements.txt

## Run

MARKET:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

LIMIT:
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 30000