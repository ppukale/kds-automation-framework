import allure
from drivers.device_manager import DeviceManager
from pages.pilot_page import PilotPage
from pages.gunner_page import GunnerPage
from pages.bombardier_page import BombardierPage
from pages.wingman_page import WingmanPage
from pages.order_display_page import OrderDisplayPage
from utils.logger import get_logger

logger = get_logger(__name__)


class KDSProcessingFlow:
    def __init__(self, device_manager: DeviceManager):
        self.device_manager = device_manager

    @allure.step("Process order through all KDS stations")
    def process_order_end_to_end(self, order_id: str) -> dict:
        results = {}
        results["pilot"] = self._process_pilot(order_id)
        results["gunner"] = self._process_gunner(order_id)
        results["bombardier"] = self._process_bombardier(order_id)
        results["wingman"] = self._process_wingman(order_id)
        results["order_display"] = self._verify_order_display(order_id)
        return results

    @allure.step("Pilot: accept order")
    def _process_pilot(self, order_id: str) -> bool:
        driver = self.device_manager.get_driver("pilot")
        page = PilotPage(driver)
        assert page.wait_for_order(order_id), f"Order {order_id} not found on Pilot"
        page.accept_order(order_id)
        accepted = page.is_order_accepted(order_id)
        page.screenshot(f"pilot_accepted_{order_id}")
        logger.info(f"[Pilot] Order {order_id} accepted: {accepted}")
        return accepted

    @allure.step("Gunner: prepare order")
    def _process_gunner(self, order_id: str) -> bool:
        driver = self.device_manager.get_driver("gunner")
        page = GunnerPage(driver)
        assert page.wait_for_order(order_id), f"Order {order_id} not found on Gunner"
        page.prepare_order(order_id)
        in_prep = page.is_order_in_preparation()
        page.screenshot(f"gunner_preparing_{order_id}")
        logger.info(f"[Gunner] Order {order_id} in preparation: {in_prep}")
        return in_prep

    @allure.step("Bombardier: bump order")
    def _process_bombardier(self, order_id: str) -> bool:
        driver = self.device_manager.get_driver("bombardier")
        page = BombardierPage(driver)
        assert page.wait_for_order(order_id), f"Order {order_id} not found on Bombardier"
        page.bump_order(order_id)
        bumped = page.is_order_bumped()
        page.screenshot(f"bombardier_bumped_{order_id}")
        logger.info(f"[Bombardier] Order {order_id} bumped: {bumped}")
        return bumped

    @allure.step("Wingman: verify order")
    def _process_wingman(self, order_id: str) -> bool:
        driver = self.device_manager.get_driver("wingman")
        page = WingmanPage(driver)
        assert page.wait_for_order(order_id), f"Order {order_id} not found on Wingman"
        page.verify_order(order_id)
        verified = page.is_order_verified()
        page.screenshot(f"wingman_verified_{order_id}")
        logger.info(f"[Wingman] Order {order_id} verified: {verified}")
        return verified

    @allure.step("Order Display: confirm order shown as ready")
    def _verify_order_display(self, order_id: str) -> bool:
        driver = self.device_manager.get_driver("order_display")
        page = OrderDisplayPage(driver)
        displayed = page.wait_for_order_ready(order_id)
        page.screenshot(f"order_display_ready_{order_id}")
        logger.info(f"[OrderDisplay] Order {order_id} displayed as ready: {displayed}")
        return displayed
