import pytest
import yaml
import os
import allure
from drivers.device_manager import DeviceManager
from drivers.playwright_driver import PlaywrightDriver
from flows.order_submission_flow import OrderSubmissionFlow
from flows.kds_processing_flow import KDSProcessingFlow
from flows.order_tracking_flow import OrderTracker

ENV_CONFIG_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "env.yaml")


def load_env_config() -> dict:
    with open(ENV_CONFIG_PATH) as f:
        config = yaml.safe_load(f)
    active = config["active_environment"]
    return config["environments"][active]


@pytest.fixture(scope="session")
def env_config():
    return load_env_config()


@pytest.fixture(scope="session")
def device_manager(env_config):
    appium_url = "http://localhost"
    manager = DeviceManager(appium_base_url=appium_url)
    yield manager
    manager.quit_all()


@pytest.fixture(scope="session")
def order_submission_flow(env_config):
    return OrderSubmissionFlow(env_config)


@pytest.fixture(scope="function")
def kds_processing_flow(device_manager):
    return KDSProcessingFlow(device_manager)


@pytest.fixture(scope="function")
def order_tracker():
    return OrderTracker()


@pytest.fixture(autouse=True)
def allure_environment(env_config):
    allure.dynamic.label("environment", "staging")
    allure.dynamic.label("framework", "kds-automation")
