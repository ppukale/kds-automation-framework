from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.logger import get_logger
from utils.screenshot_utils import take_screenshot

logger = get_logger(__name__)


class BasePage:
    DEFAULT_TIMEOUT = 30

    def __init__(self, driver, station_name: str):
        self.driver = driver
        self.station_name = station_name

    def find_element(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> None:
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        logger.debug(f"[{self.station_name}] Clicked: {locator}")

    def get_text(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> str:
        element = self.find_element(locator, timeout)
        return element.text

    def is_element_visible(self, locator: tuple, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_gone(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> None:
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def screenshot(self, name: str = "") -> str:
        label = f"{self.station_name}_{name}" if name else self.station_name
        return take_screenshot(self.driver, label)
