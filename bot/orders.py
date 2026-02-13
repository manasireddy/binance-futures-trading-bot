import logging
from binance.exceptions import BinanceAPIException
from typing import Dict, Any
from binance.client import Client


def place_market_order(
    client: Client,
    symbol: str,
    side: str,
    quantity: float,
) -> Dict[str, Any]:
    try:
        logging.info(f"Placing MARKET order: {symbol} {side} {quantity}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
        )

        logging.info(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logging.error(f"Binance API error: {e.message}")
        raise
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        raise


def place_limit_order(
    client: Client,
    symbol: str,
    side: str,
    quantity: float,
    price: float,
) -> Dict[str, Any]:
    try:
        logging.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=str(price),
            timeInForce="GTC",
        )

        logging.info(f"Order response: {response}")
        return response

    except BinanceAPIException as e:
        logging.error(f"Binance API error: {e.message}")
        raise
    except Exception as e:
        logging.error(f"Unexpected error: {str(e)}")
        raise
