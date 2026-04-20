import allure
import pytest
from utils.logger import get_logger
from utils.screenshot_utils import take_screenshot

logger = get_logger(__name__)


def pytest_runtest_setup(item):
    logger.info(f"Starting test: {item.name}")
    allure.dynamic.title(item.name)


def pytest_runtest_teardown(item, nextitem):
    logger.info(f"Finished test: {item.name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        logger.error(f"Test FAILED: {item.name}")
        driver = item.funcargs.get("driver") or _get_driver_from_fixtures(item)
        if driver:
            take_screenshot(driver, f"FAILURE_{item.name}")


def _get_driver_from_fixtures(item) -> object:
    device_manager = item.funcargs.get("device_manager")
    if device_manager and device_manager._drivers:
        return next(iter(device_manager._drivers.values()))
    return None
