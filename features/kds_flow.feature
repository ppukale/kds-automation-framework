Feature: KDS Station Processing
  As a test automation engineer
  I want to verify order processing through each KDS station
  So that orders flow correctly from Pilot to Order Display

  Background:
    Given a standard web order is prepared
    And the order is submitted via the web interface

  @kds @pilot @smoke
  Scenario: Order accepted at Pilot station
    When the order reaches the Pilot station
    Then the Pilot station should accept the order

  @kds @regression
  Scenario: Order processed through all KDS stations sequentially
    When the order is processed through all KDS stations
    Then the pilot station should show the order as completed
    And the gunner station should show the order as completed
    And the bombardier station should show the order as completed
    And the wingman station should show the order as completed
    Then the order should appear on the Order Display as ready
