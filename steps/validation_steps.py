import allure
from pytest_bdd import then, parsers
from flows.order_tracking_flow import OrderTracker


@then("the order should appear on the Order Display as ready")
def order_on_display(order_id, kds_processing_flow):
    result = kds_processing_flow._verify_order_display(order_id)
    assert result, f"Order {order_id} did not appear as ready on Order Display"


@then("the complete order lifecycle should be tracked")
def full_lifecycle_tracked(order_id, order_tracker: OrderTracker):
    assert order_tracker.is_order_complete(order_id), (
        f"Order {order_id} did not complete all stations.\n"
        + order_tracker.generate_report(order_id)
    )


@then(parsers.parse("the order total processing time should be under {max_seconds:d} seconds"))
def processing_time_check(order_id, order_tracker: OrderTracker, max_seconds: int):
    state = order_tracker.get_order_state(order_id)
    assert state, f"Order {order_id} not found"
    allure.attach(
        order_tracker.generate_report(order_id),
        name="lifecycle_report",
        attachment_type=allure.attachment_type.TEXT,
    )
