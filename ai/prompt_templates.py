FIND_ELEMENT_PROMPT = """
You are analyzing an Android app screen for a Kitchen Display System (KDS).
Given the page source XML and a description, return the XPath to locate the element.

Description: {description}
Page Source (truncated):
{page_source}

Return ONLY the XPath string, nothing else.
"""

ASSERT_ORDER_STATE_PROMPT = """
You are validating an order state on a KDS Android screen.
Given the page source XML, determine if the order with ID '{order_id}'
is currently in state '{expected_state}'.

Page Source (truncated):
{page_source}

Return JSON: {{"found": true/false, "actual_state": "...", "confidence": 0.0-1.0}}
"""

DIAGNOSE_FAILURE_PROMPT = """
A KDS automation test failed at station '{station}' for order '{order_id}'.
The following page source was captured at the time of failure.

Page Source:
{page_source}

Error: {error_message}

Provide a brief diagnosis (2-3 sentences) explaining what may have gone wrong
and suggest a fix for the locator or timing issue.
"""
