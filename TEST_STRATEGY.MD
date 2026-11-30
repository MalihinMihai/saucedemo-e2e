# Test Strategy — SauceDemo UI Automation

Automated UI test strategy for [SauceDemo](https://www.saucedemo.com), built with **Python**, **Pytest**, and **Playwright**.

---

## 1. Scope & Coverage (What We Test)

The suite validates the core e-commerce user journeys from login to order completion:

* **Authentication (`tests/test_login.py`):**
  * **Checks:** Error messages across negative scenarios (locked-out user, invalid credentials, empty username/password) using `@pytest.mark.parametrize`.
  * **Rationale:** Ensures clear user feedback and confirms unauthorized access is blocked.

* **Product Catalog (`tests/test_inventory.py`):**
  * **Checks:** Verifies the `Products` page header and that all 6 catalog items are rendered (`@pytest.mark.regression`).
  * **Rationale:** Confirms inventory loads completely right after login.

* **End-to-End Checkout (`tests/test_checkout.py`):**
  * **Checks:** Adds 2 items to the cart (`backpack`, `bike-light`), verifies cart contents, fills customer details, completes the order, and asserts `Checkout: Complete!` (`@pytest.mark.regression`).
  * **Rationale:** Validates the primary revenue-critical business flow end to end.

---

## 2. Architecture & Design Decisions

* **Page Object Model (`pages/`):** Separates page locators and actions (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`) from test assertions so UI changes only require updates in one place.
* **Resilient Locators:** Uses dedicated `data-test` attributes and user-facing Playwright locators (`get_by_placeholder`, `get_by_role`) to minimize flakiness.
* **Session Reuse (`tests/conftest.py`):** The `auth_state` fixture logs in once per session/worker and saves `storage_state`. Authenticated tests start directly on the inventory page (`logged_in_page`), keeping execution fast.
* **Environment Configuration (`.env`):** Credentials (`SAUCE_USER`, `SAUCE_PASSWORD`) are loaded via `python-dotenv` instead of being hardcoded.
* **Failure Diagnostics (`pytest.ini`):** Automatically captures screenshots, videos, and Playwright traces on failure (`retain-on-failure` / `only-on-failure`).
* **Parallel Execution:** Worker-isolated session files (`auth/{browser_name}_{worker_id}.json`) support parallel runs with `pytest-xdist`.

---

## 3. Running the Tests

```bash
cd saucedemo
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install
cp .env.example .env   # set SAUCE_USER and SAUCE_PASSWORD
pytest
```

* Run regression tests only: `pytest -m regression`
* Run in parallel: `pytest -n auto`
