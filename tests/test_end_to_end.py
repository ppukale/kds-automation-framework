import pytest
import allure
from pytest_bdd import scenario, given, when, then
from flows.order_submission_flow import OrderSubmissionFlow
from flows.kds_processing_flow import KDSProcessingFlow
from flows.order_tracking_flow import OrderTracker
from utils.assertion_utils import assert_order_id_valid, assert_all_stations_passed
from test_data.dynamic_data import generate_test_order

FEATURE_FILE = "../features/end_to_end.feature"


@allure.feature("End-to-End Order Processing")
@allure.story("Web Order Lifecycle")
@pytest.mark.e2e
@pytest.mark.smoke
def test_web_order_end_to_end(order_submission_flow, kds_processing_flow, order_tracker):
    order_data = generate_test_order("dine_in")

    with allure.step("Submit web order"):
        order_id = order_submission_flow.submit_web_order(order_data)
        assert_order_id_valid(order_id)
        order_tracker.register_order(order_id, order_data)

    with allure.step("Process through all KDS stations"):
        results = kds_processing_flow.process_order_end_to_end(order_id)
        assert_all_stations_passed(results, order_id)

    with allure.step("Verify lifecycle completion"):
        for station, passed in results.items():
            order_tracker.update_station(order_id, station, "completed" if passed else "failed")
        assert order_tracker.is_order_complete(order_id), order_tracker.generate_report(order_id)


@allure.feature("End-to-End Order Processing")
@allure.story("API Order Lifecycle")
@pytest.mark.e2e
@pytest.mark.api
def test_api_order_end_to_end(order_submission_flow, kds_processing_flow, order_tracker):
    order_data = generate_test_order("dine_in")

    with allure.step("Submit API order"):
        order_id = order_submission_flow.submit_api_order(
            "wingstop_orders.postman_collection.json",
            env_vars={"customer_name": order_data["customer_name"]},
        )
        assert_order_id_valid(order_id)
        order_tracker.register_order(order_id, order_data)

    with allure.step("Process through all KDS stations"):
        results = kds_processing_flow.process_order_end_to_end(order_id)
        assert_all_stations_passed(results, order_id)
