import logging

logger = logging.getLogger("trading_bot")


def place_market_order(client, symbol, side, quantity):
    logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")

    response = client.place_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity,
    )

    logger.info(f"Response: {response}")
    return response


def place_limit_order(client, symbol, side, quantity, price):
    logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

    response = client.place_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC",
    )

    logger.info(f"Response: {response}")
    return response
