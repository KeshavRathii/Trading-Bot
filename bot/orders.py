import logging
from .validators import validate_inputs

def place_trade(client, symbol, side, order_type, quantity, price=None):
    validate_inputs(symbol, side, order_type, quantity, price)

    order_params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        order_params["price"] = price
        order_params["timeInForce"] = "GTC"

    logging.info(f"Order Request: {order_params}")

    response = client.place_order(**order_params)

    logging.info(f"Order Response: {response}")

    return response