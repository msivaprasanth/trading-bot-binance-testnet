def validate_symbol(symbol):
    if not symbol or not symbol.upper().endswith("USDT"):
        raise ValueError("Symbol must be a valid USDT (example : BTCUSDT)")
    return symbol.upper().strip()   

def validate_side(side):
    allowed=['BUY','SELL']
    if side.upper() not in allowed:
        raise ValueError("Side must be BUY or SELL")
    return side.upper()

def validate_order_type(order_type):
    allowed=['MARKET','LIMIT']
    if order_type.upper() not in allowed:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type.upper()

def validate_quantity(quantity):
    if quantity<=0:
        raise ValueError("Quantity must be greater than 0")
    return quantity

def validate_price(order_type,price):
    if order_type.upper() == "LIMIT":
        if price is None or float(price) <=0:
            raise ValueError("Price is required for LIMIT orders")
    return price

def validate_all_inputs(symbol,side,order_type,quantity,price):
    validate_symbol(symbol)
    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)
    validate_price(order_type,price)
    return symbol,side,order_type,quantity,price