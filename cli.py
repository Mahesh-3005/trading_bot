import argparse
import logging

from bot.orders import place_market_order, place_limit_order, get_order_status
# from bot.validators import validate_side, validate_order_type, validate_price
from bot.validators import validate_side, validate_order_type, validate_price, validate_notional

from bot.logging_config import setup_logger

setup_logger()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_price(args.type, args.price)
        

        print("📦 Order Request:")
        print(vars(args))

        if args.type == "MARKET":
            response = place_market_order(
                args.symbol, args.side, args.quantity
            )
            # Poll for the final fill status since MARKET orders fill almost instantly
            response = get_order_status(args.symbol, response["orderId"])
        else:
            response = place_limit_order(
                args.symbol, args.side, args.quantity, args.price
            )

        logging.info(f"Order success: {response}")

        print("\n✅ Order Placed Successfully")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        if response.get("avgPrice") and float(response["avgPrice"]) > 0:
            print("Avg Fill Price:", response.get("avgPrice"))
        # print("\n📥 FULL RESPONSE:")
        # print(response)

    except Exception as e:
        logging.error(f"Error: {str(e)}")
        print("\n❌ Error:", str(e))


if __name__ == "__main__":
    main()