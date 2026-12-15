# Taxi Booking – QA Automation Portfolio

## 

## Project Overview

This project is a Python-based QA automation portfolio built around a taxi booking application. It demonstrates practical software testing skills using Pytest, with a focus on validating business logic, identifying defects, and building a reliable regression test suite.

The project covers fare calculations, booking decisions, booking status transitions, input validation, reusable fixtures, parametrized tests and HTML test reporting.

**Main objective:** Demonstrate how structured test design and automation can improve software quality and support reliable application delivery.
## Technologies and Tools

- Python
- Pytest
- Pytest HTML reporting
- VS Code
- Git and GitHub

## Testing Areas

### 1. Fare Calculation Testing
- Fare calculation based on distance and travel time
- Positive and negative test scenarios
- Boundary value testing
- Parametrized test cases
- Expected versus actual result analysis

### 2. Booking Decision Testing
- Customer registration validation
- Driver availability validation
- Pending payment validation
- Different combinations of booking conditions

### 3. Booking Status Transition Testing
- Pending to Confirmed
- Pending to Cancelled
- Confirmed to In Progress
- Confirmed to Cancelled
- In Progress to Completed
- Invalid status transitions

### 4. Pytest Fixtures
- Reusable test data
- Shared setup and teardown
- Customer and driver test data
- Fixture-based test execution

### 5. Test Reporting
- Pytest execution reports
- HTML reports
- Passed and failed test evidence
- Test result investigation

## Project Structure

```text
taxi-booking-qa-automation-portfolio/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── tests/
│   ├── data/
│   │   ├── README.md
│   │   └── requirements.txt
│   ├── conftest.py
│   ├── test_booking_decision.py
│   ├── test_booking_status.py
│   ├── test_fare_calculation.py
│   ├── test_fare_reporting.py
│   ├── test_fixtures.py
│   ├── test_main.py
│   └── test_parametrized.py
│
├── reports/
│   ├── fare-report.html
│   ├── fare-report-passed.html
│   ├── fare-report-failed.html
│   └── fixtures-report.html
│
├── BUG_REPORTS.md
├── .gitignore
└── README.md
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/annu0207/taxi-booking-qa-automation-portfolio.git
```

### 2. Navigate to the project folder

```bash
cd taxi-booking-qa-automation-portfolio
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install pytest pytest-html
```

### 6. Run the test suite

```bash
python -m pytest -v
```

### 7. Generate an HTML report

```bash

python -m pytest --html=reports/fare-report.html --self-contained-html

```


##   Test Execution Results

The project includes automated test execution using Python and Pytest, with detailed HTML reporting.

### Latest Test Execution Summary

| Result | Count |
|---|---:|
| Total tests | 57 |
| Passed | 57 |
| Failed | 0 |
| Pass rate | 100% |
**Note:** All 57 automated tests currently pass. Earlier test failures were investigated and resolved by correcting test expectations and function arguments.
|                                                                                                                                                            |        |
### HTML Test Report

The detailed Pytest HTML report is published using GitHub Pages.

**[View the Live HTML Test Report](https://annu0207.github.io/taxi-booking-qa-automation-portfolio/reports/fare-report.html)**

The report provides detailed information about individual test cases, execution results and failure details.

**Note:** The eight failing tests are intentionally retained for QA investigation and learning purposes. A failed assertion is not automatically a confirmed application defect.

## Defect Investigation

This portfolio includes intentionally retained test expectation mismatches for QA investigation and learning purposes.

The purpose is to demonstrate:

- Identifying differences between expected and actual results
- Reproducing test failures
- Investigating business logic and test assumptions
- Documenting findings

See [BUG_REPORTS.md](BUG_REPORTS.md) for the investigation log.

A failed assertion is not automatically a confirmed application defect. Expected results must be validated against the agreed business requirements.



## Future Improvements

The following enhancements are planned as part of the ongoing development of this QA automation portfolio:

- API automation using Python and HTTPX
- Backend testing with FastAPI
- Integration of automated tests into CI/CD pipelines
- Expanded functional and regression test coverage
- Browser automation using Playwright

These are planned improvements and are not yet implemented in the current project.

## Author

QA Engineer | Quality Engineering | Scrum Master

This project is part of my continuous learning journey in test automation and Quality Engineering.