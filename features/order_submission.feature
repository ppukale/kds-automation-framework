Feature: Order Submission
  As a test automation engineer
  I want to verify that orders can be submitted via web and API
  So that downstream KDS validation can be performed

  @web @smoke
  Scenario: Submit a standard order via web interface
    Given a standard web order is prepared
    When the order is submitted via the web interface
    Then the order should be assigned a valid order ID

  @api @smoke
  Scenario: Submit a standard order via API
    Given a standard API order is prepared
    When the order is submitted via the API
    Then the order should be assigned a valid order ID

  @web @regression
  Scenario: Submit a complex order via web interface
    Given a standard web order is prepared
    When the order is submitted via the web interface
    Then the order should be assigned a valid order ID
