# KDS Automation Framework

End-to-end automation testing framework for Kitchen Display System (KDS) order validation across 5 Android stations.

## Architecture

Orders flow: **Web/API** -> **Pilot** -> **Gunner** -> **Bombardier** -> **Wingman** -> **Order Display**

## Quick Start

```bash
pip install -r requirements.txt
playwright install chromium
cp .env.example .env   # fill in device UDIDs and credentials
pytest tests/ -m smoke --alluredir=reports/allure-results
allure serve reports/allure-results
```

## Running Tests

| Command | Description |
|---|---|
| `pytest -m smoke` | Smoke tests |
| `pytest -m regression` | Full regression |
| `pytest -m e2e` | End-to-end tests |
| `pytest -m kds` | KDS station tests only |
| `pytest -n 3 -m regression` | Parallel run (3 workers) |

## Configuration

- Device UDIDs: `config/devices.yaml`
- Environment URLs: `config/env.yaml`
- Appium capabilities: `config/capabilities/*.json`

## Reporting

```bash
allure generate reports/allure-results --clean -o reports/allure-report
allure open reports/allure-report
```
