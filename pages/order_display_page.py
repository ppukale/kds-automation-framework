from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)

ORDER_NUMBER_DISPLAY = (AppiumBy.ID, "com.wingstop.kds.display:id/order_number")
READY_INDICATOR = (AppiumBy.ID, "com.wingstop.kds.display:id/ready_indicator")
ORDER_LIST = (AppiumBy.ID, "com.wingstop.kds.display:id/ready_orders_list")
CUSTOMER_NAME = (AppiumBy.ID, "com.wingstop.kds.display:id/customer_name")


class OrderDisplayPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver, "OrderDisplay")

    def wait_for_order_ready(self, order_id: str, timeout: int = 120) -> bool:
        logger.info(f"[OrderDisplay] Waiting for order ready: {order_id}")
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

    def get_ready_orders(self) -> list:
        elements = self.find_elements(ORDER_LIST)
        return [e.text for e in elements]

    def is_order_displayed(self, order_id: str) -> bool:
        ready_orders = self.get_ready_orders()
        return order_id in ready_orders

    def get_customer_name(self) -> str:
        return self.get_text(CUSTOMER_NAME)
