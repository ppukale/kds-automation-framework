from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)

ORDER_ID_LABEL = (AppiumBy.ID, "com.wingstop.kds.wingman:id/order_id_text")
VERIFY_BUTTON = (AppiumBy.ID, "com.wingstop.kds.wingman:id/btn_verify")
ORDER_STATUS = (AppiumBy.ID, "com.wingstop.kds.wingman:id/order_status")
ITEM_CHECKLIST = (AppiumBy.ID, "com.wingstop.kds.wingman:id/item_checklist")


class WingmanPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, "Wingman")

    def wait_for_order(self, order_id: str, timeout: int = 60) -> bool:
        logger.info(f"[Wingman] Waiting for order: {order_id}")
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

    def verify_order(self, order_id: str) -> None:
        logger.info(f"[Wingman] Verifying order: {order_id}")
        self.click(VERIFY_BUTTON)

    def get_checklist_items(self) -> list:
        elements = self.find_elements(ITEM_CHECKLIST)
        return [e.text for e in elements]

    def is_order_verified(self) -> bool:
        status = self.get_text(ORDER_STATUS)
        return status.lower() == "verified"
