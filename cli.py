import argparse
import logging
from bot.orders import place_order
from bot.validators import validate_input
from bot.logging_config import setup_logger

# setup logging
setup_logger()

def print_summary(args):
    print("\n📊 ===== Order Summary =====")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.qty}")
    print(f"Price    : {args.price}")
    print("===========================\n")

def print_success(order):
    print("\n✅ ===== Order Success =====")
    print(f"Order ID     : {order.get('orderId')}")
    print(f"Status       : {order.get('status')}")
    print(f"Executed Qty : {order.get('executedQty')}")
    print(f"Avg Price    : {order.get('avgPrice')}")
    print("===========================\n")

def print_error(error_msg):
    print("\n❌ ===== Order Failed =====")
    print(f"Reason: {error_msg}")
    print("==========================\n")


def main():
    parser = argparse.ArgumentParser(
        description="🚀 Binance Futures Trading Bot CLI"
    )

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        # validation
        validate_input(args.symbol, args.side, args.type, args.qty, args.price)

        # print summary
        print_summary(args)

        logging.info(f"CLI Request: {vars(args)}")

        # place order
        order = place_order(
            args.symbol,
            args.side,
            args.type,
            args.qty,
            args.price
        )

        # success case
        if order and "error" not in order:
            print_success(order)
            logging.info(f"CLI Success: {order}")

        else:
            error_msg = order.get("error") if isinstance(order, dict) else "Unknown error"
            print_error(error_msg)
            logging.error(f"CLI Error: {error_msg}")

    except Exception as e:
        print_error(str(e))
        logging.error(f"CLI Exception: {str(e)}")


if __name__ == "__main__":
    main()