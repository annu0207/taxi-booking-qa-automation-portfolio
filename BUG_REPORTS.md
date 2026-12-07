# QA Defect and Test Investigation Log

## Purpose

This document records intentional test failures used to demonstrate QA defect identification, reproduction and investigation.

These failures are retained as learning evidence and should not be interpreted automatically as confirmed application defects. Expected results must be checked against the agreed business requirements.

## BUG-001: Fare calculation mismatch

**Test file:** `tests/test_fare_reporting.py`

**Scenario:** Calculate fare for a 10.5 km trip with a price of 15 NOK per kilometre.

- Test ID: TC001
- Expected result: 200 NOK
- Actual result: 282.50 NOK
- Status: Under investigation

**Observation:** The test expectation does not match the current fare calculation, which includes base fare, distance cost and travel-time cost.

## BUG-002: Legacy fare expectation

**Test file:** `tests/test_main.py`

**Scenario:** Calculate fare for a 10 km trip with 15 minutes of travel time.

- Expected result: 150 NOK
- Actual result: 275 NOK
- Status: Under investigation

**Observation:** The expected value reflects an earlier distance-based calculation rather than the current fare model.

## BUG-003: Booking fare expectation mismatch

**Test file:** `tests/test_main.py`

**Scenario:** Create a booking for a 42 km trip with the default travel time of zero minutes.

- Expected result: 630 NOK
- Actual result: 680 NOK
- Status: Under investigation

**Observation:** The expected value does not include the current 50 NOK base fare.

## Test execution summary

Initial full test execution:

- Total tests: 63
- Passed: 54
- Failed: 9

The failures are retained for investigation and demonstration. They should be reviewed against the current application requirements before being classified as confirmed defects.

## QA learning objectives

- Identify discrepancies between expected and actual results.
- Reproduce failures consistently.
- Understand changes in business logic.
- Distinguish test-data issues from application defects.
- Document findings clearly for developers and stakeholders.