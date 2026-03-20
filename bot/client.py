import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode

from config import API_KEY, API_SECRET, BASE_URL
from bot.logging_config import logger, log_api_response, log_error

class BinanceClient:
    def __init__(self):
        self.api_key = API_KEY
        self.api_secret = API_SECRET.encode()
        self.base_url = BASE_URL

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret,
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def _send_request(self, method, endpoint, params):
        url = self.base_url + endpoint

        params["timestamp"] = int(time.time() * 1000)
        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        try:
            logger.info(f"API_REQUEST | endpoint={endpoint} params={params}")

            if method == "POST":
                response = requests.post(url, headers=headers, params=params)
            elif method == "GET":
                response = requests.get(url, headers=headers, params=params)
            elif method == "DELETE":
                response = requests.delete(url, headers=headers, params=params)
            else:
                raise ValueError("Unsupported HTTP method")

            data = response.json()

            log_api_response(data)

            if response.status_code != 200:
                raise Exception(data)

            return data

        except requests.exceptions.RequestException as e:
            log_error(e)
            raise Exception(f"Network error: {str(e)}")

        except Exception as e:
            log_error(e)
            raise

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        return self._send_request("POST", endpoint, params)

    def get_order(self, symbol, orderId):
        endpoint = "/fapi/v1/order"
        params = {
            "symbol": symbol,
            "orderId": orderId
        }
        return self._send_request("GET", endpoint, params)

    def cancel_order(self, symbol, order_id):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "orderId": order_id
        }

        return self._send_request("DELETE", endpoint, params)
