from bot.client import get_client

client = get_client()

def place_market_order(symbol, side, quantity):
    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

def place_limit_order(symbol, side, quantity, price):
    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )


from bot.client import get_client
import time

client = get_client()

def place_market_order(symbol, side, quantity):
    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

def place_limit_order(symbol, side, quantity, price):
    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

def get_order_status(symbol, order_id, retries=5, delay=0.5):
    """Poll until the order is FILLED (or another terminal state) or retries run out."""
    terminal_states = {"FILLED", "CANCELED", "EXPIRED", "REJECTED"}
    for _ in range(retries):
        order = client.futures_get_order(symbol=symbol, orderId=order_id)
        if order["status"] in terminal_states:
            return order
        time.sleep(delay)
    return order  # return latest snapshot even if still NEW/PARTIALLY_FILLED

    