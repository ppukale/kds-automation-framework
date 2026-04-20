import json
import os
from appium import webdriver
from appium.options import AppiumOptions
from utils.logger import get_logger

logger = get_logger(__name__)

CAPS_DIR = os.path.join(os.path.dirname(__file__), "..", "config", "capabilities")

DEVICE_CAPS_MAP = {
    "pilot": "pilot_caps.json",
    "gunner": "gunner_caps.json",
    "bombardier": "bombardier_caps.json",
    "wingman": "wingman_caps.json",
    "order_display": "order_display_caps.json",
}


def create_driver(device_name: str, appium_url: str = "http://localhost:4723") -> webdriver.Remote:
    caps_file = DEVICE_CAPS_MAP.get(device_name)
    if not caps_file:
        raise ValueError(f"Unknown device: {device_name}. Valid: {list(DEVICE_CAPS_MAP.keys())}")

    caps_path = os.path.join(CAPS_DIR, caps_file)
    with open(caps_path) as f:
        caps = json.load(f)

    options = AppiumOptions()
    options.load_capabilities(caps)

    logger.info(f"Creating Appium driver for {device_name} at {appium_url}")
    driver = webdriver.Remote(f"{appium_url}/wd/hub", options=options)
    driver.implicitly_wait(10)
    return driver


def quit_driver(driver) -> None:
    if driver:
        try:
            driver.quit()
        except Exception:
            pass
