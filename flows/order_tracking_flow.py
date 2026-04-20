import allure
from typing import Optional
from utils.logger import get_logger

logger = get_logger(__name__)


class OrderTracker:
    def __init__(self):
        self._orders: dict = {}

    def register_order(self, order_id: str, metadata: dict = None) -> None:
        self._orders[order_id] = {
            "order_id": order_id,
            "metadata": metadata or {},
            "stations": {},
            "status": "created",
        }
        logger.info(f"Order registered: {order_id}")

    def update_station(self, order_id: str, station: str, status: str, details: dict = None) -> None:
        if order_id not in self._orders:
            raise KeyError(f"Order not registered: {order_id}")
        self._orders[order_id]["stations"][station] = {
            "status": status,
            "details": details or {},
        }
        logger.info(f"Order {order_id} at {station}: {status}")

    def get_order_state(self, order_id: str) -> Optional[dict]:
        return self._orders.get(order_id)

    def is_order_complete(self, order_id: str) -> bool:
        order = self._orders.get(order_id, {})
        required = {"pilot", "gunner", "bombardier", "wingman", "order_display"}
        completed = {
            s for s, d in order.get("stations", {}).items()
            if d.get("status") in ("accepted", "prepared", "bumped", "verified", "displayed")
        }
        return required.issubset(completed)

    @allure.step("Generate order lifecycle report")
    def generate_report(self, order_id: str) -> str:
        order = self._orders.get(order_id)
        if not order:
            return f"Order {order_id} not found"
        lines = [f"Order: {order_id}", f"Status: {order['status']}"]
        for station, data in order["stations"].items():
            lines.append(f"  {station}: {data['status']}")
        report = "\n".join(lines)
        logger.info(report)
        return report
