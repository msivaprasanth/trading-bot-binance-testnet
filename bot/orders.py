from binance.exceptions import BinanceAPIException  # type: ignore
from bot.logging_config import setup_logger

logger =  setup_logger()

def place_market_order(client,symbol,side,quantity):
    try:
        logger.info(f"Placing Market Order {symbol} {side} qty={quantity}")
        res = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"Order Response : {res}")
        return res
    except BinanceAPIException as e:
        logger.error(f"Binance API  Error : {e} ")
        raise
    except Exception as e:
        logger.info(f"Unexcepted Error : {e}")
        raise

def place_limit_order(client,symbol,side,quantity,price):
    try:
        logger.info(f"Placing Limit order {symbol} {side} qty={quantity} price={price}")
        res = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logger.info(f"Order Response : {res}")
        return res
    except BinanceAPIException as e:
        logger.info(f"Binance API Error : {e}")
        raise
    except Exception as e:
        logger.info(f"Unexcepted Error : {e}")
        raise
    