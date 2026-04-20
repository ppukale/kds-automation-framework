import allure
from pytest_bdd import given, when, then, parsers
from flows.kds_processing_flow import KDSProcessingFlow


@when("the order reaches the Pilot station")
def order_reaches_pilot(order_id, kds_processing_flow: KDSProcessingFlow):
    result = kds_processing_flow._process_pilot(order_id)
    assert result, f"Order {order_id} was not accepted at Pilot"


@then("the Pilot station should accept the order")
def pilot_accepts_order(order_id, kds_processing_flow: KDSProcessingFlow):
    pass  # validation already done in _process_pilot


@when("the order is processed through all KDS stations")
def process_all_stations(order_id, kds_processing_flow: KDSProcessingFlow, order_tracker):
    results = kds_processing_flow.process_order_end_to_end(order_id)
    for station, result in results.items():
        order_tracker.update_station(order_id, station, "completed" if result else "failed")
    allure.attach(
        str(results),
        name="kds_station_results",
        attachment_type=allure.attachment_type.TEXT,
    )


@then(parsers.parse("the {station} station should show the order as {expected_status}"))
def station_shows_status(station, expected_status, order_id, order_tracker):
    state = order_tracker.get_order_state(order_id)
    assert state, f"Order {order_id} not found in tracker"
    station_data = state["stations"].get(station, {})
    assert station_data.get("status") == expected_status, (
        f"Station {station} expected '{expected_status}' but got '{station_data.get('status')}'"
    )
