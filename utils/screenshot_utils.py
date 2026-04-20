import os
import allure
from datetime import datetime
from utils.logger import get_logger

logger = get_logger(__name__)

SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "..", "reports", "screenshots")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def take_screenshot(driver, name: str) -> str:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.png"
    filepath = os.path.join(SCREENSHOT_DIR, filename)

    driver.save_screenshot(filepath)
    logger.info(f"Screenshot saved: {filepath}")

    with open(filepath, "rb") as f:
        allure.attach(
            f.read(),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )
    return filepath
