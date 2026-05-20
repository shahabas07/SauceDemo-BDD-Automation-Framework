# SauceDemo QA Automation Framework

A production-grade, end-to-end automation framework for [Sauce Demo](https://www.saucedemo.com/), built with:

| Tool | Role |
|------|------|
| **Python 3.10+** | Primary language |
| **Selenium 4** | Browser automation |
| **Behave** | BDD test runner (Gherkin) |
| **Pytest** | Direct unit-style test runner |
| **Page Object Model** | Clean, reusable page abstraction layer |
| **webdriver-manager** | Auto-download browser drivers |
| **pytest-html** | Rich HTML test reports |

---

## 📁 Project Structure

```
saucedemo/
├── conftest.py                    # Pytest fixtures (driver, pages, sessions)
├── pytest.ini                     # Pytest configuration & HTML report settings
├── behave.ini                     # Behave runner configuration
├── requirements.txt               # Python dependencies
│
├── pages/                         # Page Object Model (POM)
│   ├── base_page.py               # BasePage — explicit waits, common actions
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_page.py           # Covers step-one & step-two
│   └── checkout_complete_page.py
│
├── features/                      # BDD layer (Behave)
│   ├── environment.py             # Browser hooks, failure screenshots
│   ├── login.feature
│   ├── inventory.feature
│   ├── cart.feature
│   ├── checkout.feature
│   └── steps/
│       ├── login_steps.py
│       ├── inventory_steps.py
│       ├── cart_steps.py
│       └── checkout_steps.py
│
├── tests/                         # Pytest direct test layer
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── utils/
│   ├── config.py                  # Centralised settings (URL, credentials, timeouts)
│   ├── driver_factory.py          # Chrome / Firefox / Edge factory
│   └── helpers.py                 # Screenshot, timestamp, sort helpers
│
└── reports/                       # Auto-generated reports & screenshots
    └── screenshots/
```

---

## ⚡ Quick Start

### 1. Clone the repository

```bash
git clone <repo-url>
cd saucedemo
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** `webdriver-manager` will automatically download the correct ChromeDriver — no manual setup needed.

---

## 🚀 Running Tests

### Run all Pytest tests (with HTML report)

```bash
pytest
```

> Report saved to `reports/pytest_report.html`

### Run a specific test file

```bash
pytest tests/test_login.py -v
pytest tests/test_checkout.py -v
```

### Run tests by marker

```bash
pytest -m login         # only login tests
pytest -m inventory     # only inventory tests
pytest -m cart          # only cart tests
pytest -m checkout      # only checkout tests
```

### Run all BDD / Behave tests

```bash
behave
```

### Run a specific BDD feature

```bash
behave features/login.feature
behave features/checkout.feature
```

### Run in headless mode (CI-friendly)

Edit `utils/config.py`:

```python
HEADLESS: bool = True
```

Or use a different browser:

```python
BROWSER: str = "firefox"  # chrome | firefox | edge
```

---

## 📊 Reports

| Report | Location |
|--------|----------|
| **pytest-html** | `reports/pytest_report.html` |
| **Failure screenshots (pytest)** | `reports/screenshots/FAILED_<test_name>.png` |
| **Failure screenshots (behave)** | `reports/screenshots/FAILED_<scenario_name>.png` |

---

## 🏗️ Architecture Decisions

- **Explicit waits only** — `implicitly_wait` is set to `0`. Every element interaction uses `WebDriverWait` with `expected_conditions`.
- **POM with BasePage** — All pages inherit `BasePage`, which centralises wait logic, click, type, visibility checks, and screenshots.
- **Dual test layers** — Behave BDD for stakeholder-readable scenarios; Pytest for fine-grained parametrised assertions and fixture reuse.
- **DriverFactory** — Cleanly separates driver creation from test logic, supports Chrome/Firefox/Edge, and handles headless mode.
- **Auto-screenshot on failure** — Both Behave (`environment.py`) and Pytest (`conftest.py`) hooks automatically capture screenshots.

---

## 🔑 Test Credentials (built-in to SauceDemo)

| Username | Password | Notes |
|----------|----------|-------|
| `standard_user` | `secret_sauce` | Default valid user |
| `locked_out_user` | `secret_sauce` | Blocked — triggers error |
| `problem_user` | `secret_sauce` | Broken images / UI |
| `performance_glitch_user` | `secret_sauce` | Slow login |

---

## 🧪 Test Coverage Summary

| Area | Pytest Tests | BDD Scenarios |
|------|-------------|---------------|
| Login | 10 (incl. 4 parametrised) | 7 |
| Inventory | 13 | 8 |
| Cart | 9 | 6 |
| Checkout | 14 (incl. 3 parametrised) | 7 |
| **Total** | **~46** | **28** |
