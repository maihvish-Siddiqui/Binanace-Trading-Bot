import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    """
    Places an order on Binance Futures.

    :param client: Binance client
    :param symbol: Trading pair (e.g., BTCUSDT)
    :param side: BUY or SELL
    :param order_type: MARKET or LIMIT
    :param quantity: Amount to trade
    :param price: Required for LIMIT orders
    """

    try:
        print("🚀 Inside place_order function")  # Debug

        logging.info(f"Placing order: {symbol} | {side} | {order_type} | Qty: {quantity} | Price: {price}")

        # MARKET ORDER
        if order_type.upper() == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )

        # LIMIT ORDER
        elif order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")

            response = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="LIMIT",
                quantity=quantity,
                price=str(price),  # Binance expects string
                timeInForce="GTC"
            )
            print("RAW BINANCE RESPONSE:", response) 

        else:
            raise ValueError("Invalid order type. Use MARKET or LIMIT")

        logging.info(f"Order Response: {response}")

        return response

    except Exception as e:
        logging.error(f"❌ Error placing order: {e}")
        print(f"❌ Error placing order: {e}")
        raise