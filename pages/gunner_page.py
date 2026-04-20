from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)

ORDER_ID_LABEL = (AppiumBy.ID, "com.wingstop.kds.gunner:id/order_id_text")
PREPARE_BUTTON = (AppiumBy.ID, "com.wingstop.kds.gunner:id/btn_prepare")
ORDER_STATUS = (AppiumBy.ID, "com.wingstop.kds.gunner:id/order_status")
ITEM_LIST = (AppiumBy.ID, "com.wingstop.kds.gunner:id/item_list")


class GunnerPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, "Gunner")

    def wait_for_order(self, order_id: str, timeout: int = 60) -> bool:
        logger.info(f"[Gunner] Waiting for order: {order_id}")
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

    def prepare_order(self, order_id: str) -> None:
        logger.info(f"[Gunner] Preparing order: {order_id}")
        self.click(PREPARE_BUTTON)

    def get_order_items(self) -> list:
        elements = self.find_elements(ITEM_LIST)
        return [e.text for e in elements]

    def is_order_in_preparation(self) -> bool:
        status = self.get_text(ORDER_STATUS)
        return status.lower() in ("preparing", "in_progress")
