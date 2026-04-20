from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)

ORDER_ID_LABEL = (AppiumBy.ID, "com.wingstop.kds.bombardier:id/order_id_text")
BUMP_BUTTON = (AppiumBy.ID, "com.wingstop.kds.bombardier:id/btn_bump")
ORDER_STATUS = (AppiumBy.ID, "com.wingstop.kds.bombardier:id/order_status")
TIMER_DISPLAY = (AppiumBy.ID, "com.wingstop.kds.bombardier:id/order_timer")


class BombardierPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, "Bombardier")

    def wait_for_order(self, order_id: str, timeout: int = 60) -> bool:
        logger.info(f"[Bombardier] Waiting for order: {order_id}")
        locator = (AppiumBy.XPATH, f"//android.widget.TextView[@text='{order_id}']")
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def bump_order(self, order_id: str) -> None:
        logger.info(f"[Bombardier] Bumping order: {order_id}")
        self.click(BUMP_BUTTON)

    def get_elapsed_time(self) -> str:
        return self.get_text(TIMER_DISPLAY)

    def is_order_bumped(self) -> bool:
        return not self.is_element_visible(BUMP_BUTTON, timeout=3)
