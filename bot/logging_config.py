import logging
import os

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "trading.log")


def setup_logger():
    # Create logs directory if not exists
    os.makedirs(LOG_DIR, exist_ok=True)

    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    # File handler
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.INFO)

    # Formatter
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger


# Global logger instance
logger = setup_logger()

# Helper Logging Functions

def log_order_request(data):
    logger.info(
        f"ORDER_REQUEST | symbol={data.get('symbol')} "
        f"side={data.get('side')} type={data.get('type')} "
        f"qty={data.get('quantity')} price={data.get('price')}"
    )


def log_api_response(data):
    logger.info(
        f"API_RESPONSE | orderId={data.get('orderId')} "
        f"status={data.get('status')} raw={data}"
    )


def log_order_update(data):
    logger.info(
        f"ORDER_UPDATE | orderId={data.get('orderId')} "
        f"status={data.get('status')} "
        f"executedQty={data.get('executedQty')} "
        f"avgPrice={data.get('avgPrice')}"
    )


def log_success(order_id):
    logger.info(f"ORDER_SUCCESS | orderId={order_id} completed")


def log_error(error):
    logger.error(f"ERROR | {str(error)}")