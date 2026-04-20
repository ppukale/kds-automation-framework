from typing import Dict, Optional
import yaml
import os
from drivers.appium_driver import create_driver, quit_driver
from utils.logger import get_logger

logger = get_logger(__name__)

DEVICES_CONFIG = os.path.join(os.path.dirname(__file__), "..", "config", "devices.yaml")
STATION_ORDER = ["pilot", "gunner", "bombardier", "wingman", "order_display"]


class DeviceManager:
    def __init__(self, appium_base_url: str = "http://localhost"):
        self.appium_base_url = appium_base_url
        self._drivers: Dict[str, object] = {}
        self._device_config = self._load_config()

    def _load_config(self) -> dict:
        with open(DEVICES_CONFIG) as f:
            return yaml.safe_load(f)["devices"]

    def get_driver(self, station: str):
        if station not in self._drivers:
            port = self._device_config[station]["appium_port"]
            url = f"{self.appium_base_url}:{port}"
            self._drivers[station] = create_driver(station, url)
            logger.info(f"Driver created for station: {station}")
        return self._drivers[station]

    def get_all_drivers(self) -> Dict[str, object]:
        for station in STATION_ORDER:
            self.get_driver(station)
        return self._drivers

    def quit_driver(self, station: str) -> None:
        driver = self._drivers.pop(station, None)
        quit_driver(driver)
        logger.info(f"Driver quit for station: {station}")

    def quit_all(self) -> None:
        for station in list(self._drivers.keys()):
            self.quit_driver(station)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.quit_all()
