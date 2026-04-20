import allure
from pytest_bdd import given, when, then, parsers
from flows.order_submission_flow import OrderSubmissionFlow
from flows.order_tracking_flow import OrderTracker
from test_data.dynamic_data import generate_test_order


@given("a standard web order is prepared", target_fixture="order_data")
def prepare_web_order():
    return generate_test_order("dine_in")


@given("a standard API order is prepared", target_fixture="order_data")
def prepare_api_order():
    return generate_test_order("dine_in")


@when("the order is submitted via the web interface", target_fixture="order_id")
def submit_web_order(order_data, order_submission_flow):
    order_id = order_submission_flow.submit_web_order(order_data)
    allure.attach(order_id, name="order_id", attachment_type=allure.attachment_type.TEXT)
    return order_id


@when("the order is submitted via the API", target_fixture="order_id")
def submit_api_order(order_data, order_submission_flow):
    order_id = order_submission_flow.submit_api_order(
        "wingstop_orders.postman_collection.json",
        env_vars={"customer_name": order_data["customer_name"]},
    )
    allure.attach(order_id, name="order_id", attachment_type=allure.attachment_type.TEXT)
    return order_id


@then("the order should be assigned a valid order ID")
def validate_order_id(order_id):
    assert order_id, "Order ID should not be empty"
    assert len(order_id) > 3, f"Order ID too short: {order_id}"
