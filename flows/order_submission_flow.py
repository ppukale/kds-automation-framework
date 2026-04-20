import allure
from drivers.playwright_driver import PlaywrightDriver
from api.newman_runner import NewmanRunner
from utils.logger import get_logger

logger = get_logger(__name__)


class OrderSubmissionFlow:
    def __init__(self, env_config: dict):
        self.env_config = env_config
        self.base_url = env_config["base_url"]

    @allure.step("Submit web order via Playwright")
    def submit_web_order(self, order_data: dict) -> str:
        with PlaywrightDriver(headless=False) as pw:
            page = pw.page
            logger.info(f"Navigating to {self.base_url}")
            page.goto(self.base_url)

            # Navigate to menu
            page.click("[data-testid='menu-link']")
            page.wait_for_load_state("networkidle")

            # Select items
            for item in order_data.get("items", []):
                self._select_menu_item(page, item)

            # Proceed to checkout
            page.click("[data-testid='cart-button']")
            page.click("[data-testid='checkout-button']")

            # Fill customer details
            page.fill("[data-testid='customer-name']", order_data.get("customer_name", "Test User"))
            page.click("[data-testid='place-order-button']")
            page.wait_for_selector("[data-testid='order-confirmation']")

            order_id = page.locator("[data-testid='order-id']").text_content()
            logger.info(f"Web order placed: {order_id}")
            return order_id.strip()

    def _select_menu_item(self, page, item: dict) -> None:
        page.click(f"[data-testid='menu-item-{item['item_id']}']")
        if "flavor" in item:
            page.select_option("[data-testid='flavor-select']", item["flavor"])
        page.click("[data-testid='add-to-cart']")

    @allure.step("Submit API order via Newman")
    def submit_api_order(self, collection_name: str, env_vars: dict = None) -> str:
        runner = NewmanRunner()
        result = runner.run_collection(collection_name, env_vars=env_vars)
        order_id = result.get("order_id")
        logger.info(f"API order placed: {order_id}")
        return order_id
