Feature: End-to-End Order Processing
  As a QA engineer
  I want to validate the complete order lifecycle
  So that I can confirm orders flow correctly from submission to display

  @e2e @smoke
  Scenario: Complete order lifecycle via web submission
    Given a standard web order is prepared
    When the order is submitted via the web interface
    Then the order should be assigned a valid order ID
    When the order is processed through all KDS stations
    Then the order should appear on the Order Display as ready
    And the complete order lifecycle should be tracked

  @e2e @api
  Scenario: Complete order lifecycle via API submission
    Given a standard API order is prepared
    When the order is submitted via the API
    Then the order should be assigned a valid order ID
    When the order is processed through all KDS stations
    Then the order should appear on the Order Display as ready
    And the complete order lifecycle should be tracked

  @e2e @performance
  Scenario: Order processing completed within acceptable time
    Given a standard web order is prepared
    When the order is submitted via the web interface
    And the order is processed through all KDS stations
    Then the order total processing time should be under 300 seconds
