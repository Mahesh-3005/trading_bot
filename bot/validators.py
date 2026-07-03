def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Type must be MARKET or LIMIT")

def validate_price(order_type, price):
    if order_type == "LIMIT" and price is None:
        raise ValueError("Price required for LIMIT order")

def validate_notional(price, quantity):
    if price and price * quantity < 50:
        raise ValueError("Order value must be at least 50 USDT")