import time
from typing import Callable, Any, Optional
from utils.logger import get_logger

logger = get_logger(__name__)


def wait_until(
    condition: Callable[[], bool],
    timeout: int = 30,
    poll_interval: float = 0.5,
    error_message: str = "Condition not met within timeout",
) -> None:
    end_time = time.time() + timeout
    while time.time() < end_time:
        if condition():
            return
        time.sleep(poll_interval)
    raise TimeoutError(error_message)


def wait_for_value(
    getter: Callable[[], Any],
    expected: Any,
    timeout: int = 30,
    poll_interval: float = 0.5,
) -> Any:
    end_time = time.time() + timeout
    while time.time() < end_time:
        value = getter()
        if value == expected:
            return value
        time.sleep(poll_interval)
    raise TimeoutError(f"Expected '{expected}', last value: {getter()}")
