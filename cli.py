import argparse
from bot.orders import place_order
from bot.validators import validate_order
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

    print("\nOrder Request:")
    print(vars(args))

    result = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    if result:
        print("\nOrder Success:")
        print(f"Order ID: {result.get('orderId')}")
        print(f"Status: {result.get('status')}")
        print(f"Executed Qty: {result.get('executedQty')}")
        print(f"Avg Price: {result.get('avgPrice', 'N/A')}")
    else:
        print("Order Failed")

except Exception as e:
    print(f"Error: {e}")