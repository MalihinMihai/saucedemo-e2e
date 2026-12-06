# SauceDemo UI Test Automation

End-to-end UI test suite for [SauceDemo](https://www.saucedemo.com) built with **Python**, **Pytest**, and **Playwright** using the **Page Object Model (POM)**.

## Structure

* `pages/` — Page Objects (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`)
* `tests/` — Test suites (`test_login.py`, `test_inventory.py`, `test_checkout.py`) and fixtures (`conftest.py`)
* `pytest.ini` — Pytest configuration, markers (`smoke`, `regression`), and failure artifacts (trace, screenshot, video)
* `TEST_STRATEGY.MD` — Test coverage and architecture overview

## Key Highlights

* **Page Object Model** for clean, maintainable tests
* **Session reuse (`storage_state`)** so authenticated tests skip repetitive logins
* **Parametrized negative login tests** and **E2E checkout flow**
* **Automatic failure diagnostics** (screenshots, videos, and Playwright traces)
* **Parallel-ready** via `pytest-xdist`

## Quick Start

```bash
# 1. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 2. Install dependencies and Playwright browser
pip install -r requirements.txt
playwright install chromium  # On Linux CI: playwright install --with-deps chromium

# 3. Configure environment variables
cp .env.example .env
```

Update `.env` with valid SauceDemo credentials:

```env
SAUCE_USER=standard_user
SAUCE_PASSWORD=secret_sauce
```

## Running Tests & Generating Reports

* **Run all tests:** `pytest`
* **Run regression suite:** `pytest -m regression`
* **Run in parallel:** `pytest -n auto`
* **Generate a self-contained HTML test report:**
  ```bash
  pytest -v --html=report.html --self-contained-html
  ```

## Test Report

![SauceDemo UI Test Report](docs/test-report.png)
