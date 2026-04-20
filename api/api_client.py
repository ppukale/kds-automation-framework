import requests
from utils.logger import get_logger

logger = get_logger(__name__)


class APIClient:
    def __init__(self, base_url: str, auth_token: str = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        if auth_token:
            self.session.headers.update({"Authorization": f"Bearer {auth_token}"})
        self.session.headers.update({"Content-Type": "application/json"})

    def place_order(self, order_payload: dict) -> dict:
        url = f"{self.base_url}/orders"
        logger.info(f"Placing order: POST {url}")
        response = self.session.post(url, json=order_payload)
        response.raise_for_status()
        data = response.json()
        logger.info(f"Order placed: {data.get('order_id')}")
        return data

    def get_order(self, order_id: str) -> dict:
        url = f"{self.base_url}/orders/{order_id}"
        response = self.session.get(url)
        response.raise_for_status()
        return response.json()

    def get_order_status(self, order_id: str) -> str:
        order = self.get_order(order_id)
        return order.get("status", "unknown")

    def cancel_order(self, order_id: str) -> dict:
        url = f"{self.base_url}/orders/{order_id}/cancel"
        response = self.session.post(url)
        response.raise_for_status()
        return response.json()
