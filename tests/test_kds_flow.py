import pytest
import allure
from flows.kds_processing_flow import KDSProcessingFlow
from flows.order_tracking_flow import OrderTracker
from utils.assertion_utils import assert_station_result
from test_data.dynamic_data import generate_test_order


@allure.feature("KDS Station Processing")
@allure.story("Pilot Station")
@pytest.mark.kds
@pytest.mark.pilot
def test_pilot_accepts_order(order_submission_flow, kds_processing_flow, order_tracker):
    order_data = generate_test_order()
    order_id = order_submission_flow.submit_web_order(order_data)
    order_tracker.register_order(order_id, order_data)

    result = kds_processing_flow._process_pilot(order_id)
    assert_station_result("pilot", result, order_id)
    order_tracker.update_station(order_id, "pilot", "completed" if result else "failed")


@allure.feature("KDS Station Processing")
@allure.story("Full Station Flow")
@pytest.mark.kds
@pytest.mark.regression
def test_full_kds_station_flow(order_submission_flow, kds_processing_flow, order_tracker):
    order_data = generate_test_order()
    order_id = order_submission_flow.submit_web_order(order_data)
    order_tracker.register_order(order_id, order_data)

    stations = ["pilot", "gunner", "bombardier", "wingman", "order_display"]
    process_methods = {
        "pilot": kds_processing_flow._process_pilot,
        "gunner": kds_processing_flow._process_gunner,
        "bombardier": kds_processing_flow._process_bombardier,
        "wingman": kds_processing_flow._process_wingman,
        "order_display": kds_processing_flow._verify_order_display,
    }

    for station in stations:
        with allure.step(f"Processing at {station}"):
            result = process_methods[station](order_id)
            assert_station_result(station, result, order_id)
            order_tracker.update_station(order_id, station, "completed")
