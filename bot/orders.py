import time
from bot.client import BinanceClient
from bot.validators import validate_order_inputs
from bot.logging_config import (
    logger,
    log_order_request,
    log_api_response,
    log_order_update,
    log_success,
    log_error
)


def place_order(symbol, side, order_type, quantity, price=None):
    try:
        # Validate inputs
        validated = validate_order_inputs(
            symbol, side, order_type, quantity, price
        )

        log_order_request(validated)

        # Initialize client
        client = BinanceClient()

        start = time.time()

        # Place order
        response = client.place_order(
            symbol=validated["symbol"],
            side=validated["side"],
            order_type=validated["type"],
            quantity=validated["quantity"],
            price=validated["price"],
        )

        end = time.time()
        logger.info(f"EXECUTION_TIME | {round(end - start, 2)} sec")

        log_api_response(response)

        order_id = response.get("orderId")

        # Refetch order after short delay

        updated = client.get_order(symbol, order_id)

        log_order_update(updated)

        # Extract useful fields
        result = {
            "orderId": updated.get("orderId"),
            "status": updated.get("status"),
            "executedQty": updated.get("executedQty"),
            "avgPrice": updated.get("avgPrice", "N/A"),
            "symbol": updated.get("symbol"),
            "side": updated.get("side"),
            "type": updated.get("type"),
        }

        log_success(order_id)
	
        return {
            "success": True,
            "data": result
        }

    except Exception as e:
        logger.error(e)

        return {
            "success": False,
            "error": str(e)
        }

def cancel_order(symbol, order_id):
    try:
        client = BinanceClient()

        response = client.cancel_order(symbol, order_id)

        logger.info(f"ORDER_CANCELLED | orderId={order_id}")

        return {
            "success": True,
            "data": response
        }

    except Exception as e:
        log_error(e)

        return {
            "success": False,
            "error": str(e)
        }