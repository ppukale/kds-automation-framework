import allure
from pytest_bdd import before_scenario, after_scenario
from utils.logger import get_logger

logger = get_logger(__name__)


def before_scenario_hook(request, feature, scenario):
    logger.info(f"BDD Scenario starting: {scenario.name}")
    allure.dynamic.story(scenario.name)
    allure.dynamic.feature(feature.name)


def after_scenario_hook(request, feature, scenario):
    logger.info(f"BDD Scenario completed: {scenario.name}")
