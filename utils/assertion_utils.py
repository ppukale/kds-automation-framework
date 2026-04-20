import allure
from utils.logger import get_logger

logger = get_logger(__name__)


def assert_order_id_valid(order_id: str) -> None:
    assert order_id, "Order ID must not be empty"
    assert isinstance(order_id, str), f"Order ID must be a string, got {type(order_id)}"
    assert len(order_id) >= 4, f"Order ID too short: '{order_id}'"
    logger.info(f"Order ID validated: {order_id}")


def assert_station_result(station: str, result: bool, order_id: str) -> None:
    with allure.step(f"Assert {station} processed order {order_id}"):
        assert result, f"Station '{station}' failed to process order '{order_id}'"
        logger.info(f"[{station}] Order {order_id} assertion passed")


def assert_all_stations_passed(results: dict, order_id: str) -> None:
    failed = [station for station, passed in results.items() if not passed]
    assert not failed, (
        f"Order {order_id} failed at stations: {', '.join(failed)}"
    )
