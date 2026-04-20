from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)

ORDER_CARD = (AppiumBy.XPATH, "//android.view.ViewGroup[@content-desc='order-card']")
ORDER_ID_LABEL = (AppiumBy.ID, "com.wingstop.kds.pilot:id/order_id_text")
ACCEPT_BUTTON = (AppiumBy.ID, "com.wingstop.kds.pilot:id/btn_accept")
ORDER_STATUS = (AppiumBy.ID, "com.wingstop.kds.pilot:id/order_status")


class PilotPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, "Pilot")

    def wait_for_order(self, order_id: str, timeout: int = 60) -> bool:
        logger.info(f"[Pilot] Waiting for order: {order_id}")
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        locator = (AppiumBy.XPATH, f"//android.widget.TextView[@text='{order_id}']")
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            logger.warning(f"[Pilot] Order {order_id} not found within {timeout}s")
            return False

    def accept_order(self, order_id: str) -> None:
        logger.info(f"[Pilot] Accepting order: {order_id}")
        self.click(ACCEPT_BUTTON)

    def get_order_status(self) -> str:
        return self.get_text(ORDER_STATUS)

    def is_order_accepted(self, order_id: str) -> bool:
        status = self.get_order_status()
        logger.info(f"[Pilot] Order {order_id} status: {status}")
        return status.lower() in ("accepted", "processing")
