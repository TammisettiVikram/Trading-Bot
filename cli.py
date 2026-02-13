import argparse
import logging
from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    ValidationError,
)
from bot.logging_config import setup_logging


def main():
    logger = setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", required=False, type=float)

    args = parser.parse_args()

    try:
        # Validate
        validate_symbol(args.symbol)
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.type, args.price)

        client = BinanceFuturesClient()

        print("\n=== ORDER REQUEST ===")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price: {args.price}")

        if args.type == "MARKET":
            response = place_market_order(
                client, args.symbol, args.side, args.quantity
            )
        else:
            response = place_limit_order(
                client, args.symbol, args.side, args.quantity, args.price
            )

        print("\n=== ORDER RESPONSE ===")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")

        print("\n✔ Order placed successfully")

    except ValidationError as ve:
        print(f"\n❌ Validation Error: {ve}")
        logging.error(str(ve))

    except Exception as e:
        print(f"\n❌ Error: {e}")
        logging.exception("Unhandled exception occurred")


if __name__ == "__main__":
    main()
