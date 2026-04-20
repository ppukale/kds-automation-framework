from typing import Tuple, Optional, List
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException
from ai.mcp_client import MCPClient
from utils.logger import get_logger
from utils.retry_utils import retry

logger = get_logger(__name__)

LocatorType = Tuple[str, str]


class SelfHealingLocator:
    """
    Attempts primary locator first; falls back to alternative locators,
    then MCP AI if all fail.
    """

    def __init__(self, driver, primary: LocatorType, alternatives: List[LocatorType] = None):
        self.driver = driver
        self.primary = primary
        self.alternatives = alternatives or []
        self.mcp = MCPClient(driver)

    @retry(max_attempts=2, delay=0.5, exceptions=(NoSuchElementException,))
    def find(self, description: str = ""):
        for locator in [self.primary] + self.alternatives:
            try:
                element = self.driver.find_element(*locator)
                if element:
                    logger.debug(f"Found element with locator: {locator}")
                    return element
            except NoSuchElementException:
                continue

        # AI fallback
        if description:
            logger.info(f"All locators failed, using MCP AI for: '{description}'")
            return self.mcp.find_element_by_description(description)

        raise NoSuchElementException(
            f"Element not found. Primary: {self.primary}, "
            f"Alternatives: {self.alternatives}"
        )
