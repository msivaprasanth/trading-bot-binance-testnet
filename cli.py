import argparse
from bot.logging_config import setup_logger
from bot.client import BinanceClient
from bot.orders import place_limit_order, place_market_order
from bot.validators import validate_all_inputs

logger = setup_logger()

parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol",required=True,help="Trading Symbol (example : BTCUSDT)")
parser.add_argument("--side",required=True,help="Order side BUY or SELL")
parser.add_argument("--type",required=True,help="Order type MARKET or LIMIT")
parser.add_argument("--quantity",required=True,type=float,help="Order Quantity")
parser.add_argument("--price",type=float,help="Price for LIMIT orders")

def main():
    args = parser.parse_args()
    try:
        logger.info("Application Started")
        symbol,side,order_type,quantity,price = validate_all_inputs(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )
        client = BinanceClient().get_client()
        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")

        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)

        elif order_type == "LIMIT":
            response = place_limit_order(client, symbol, side, quantity, price)

        if response:
            print("\n========== ORDER RESPONSE ==========")
            print(f"Order ID: {response.get('orderId')}")
            print(f"Status: {response.get('status')}")
            print(f"Executed Qty: {response.get('executedQty')}")
            print(f"Average Price: {response.get('avgPrice')}")
        else:
            print("Order failed. No response returned.")
    except Exception as e : 
        logger.error(f"Order Failed : {str(e)}")
        print(f"Order Failed : {str(e)}")
if __name__ == "__main__":
    main()