"""
conftest.py — Pytest fixtures shared across all test modules.
"""

import os
import pytest

from utils.driver_factory import DriverFactory
from utils.config import Config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_complete_page import CheckoutCompletePage


# ---------------------------------------------------------------------------
# Hooks
# ---------------------------------------------------------------------------

def pytest_configure(config):
    """Ensure report and screenshot directories exist before tests run."""
    os.makedirs(Config.REPORT_DIR, exist_ok=True)
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)


def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the pytest-html report on test failure."""
    if call.when == "call" and call.excinfo is not None:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_path = os.path.join(
                Config.SCREENSHOT_DIR,
                f"FAILED_{item.name}.png"
            )
            driver.save_screenshot(screenshot_path)


# ---------------------------------------------------------------------------
# Driver fixture
# ---------------------------------------------------------------------------

@pytest.fixture(scope="function")
def driver():
    """
    Yield a fresh WebDriver instance per test function.
    Quits the browser after the test completes (pass or fail).
    """
    web_driver = DriverFactory.get_driver()
    yield web_driver
    web_driver.quit()


# ---------------------------------------------------------------------------
# Page Object fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="function")
def login_page(driver):
    """Return a LoginPage backed by the current driver."""
    return LoginPage(driver)


@pytest.fixture(scope="function")
def inventory_page(driver):
    """Return an InventoryPage backed by the current driver."""
    return InventoryPage(driver)


@pytest.fixture(scope="function")
def cart_page(driver):
    """Return a CartPage backed by the current driver."""
    return CartPage(driver)


@pytest.fixture(scope="function")
def checkout_page(driver):
    """Return a CheckoutPage backed by the current driver."""
    return CheckoutPage(driver)


@pytest.fixture(scope="function")
def checkout_complete_page(driver):
    """Return a CheckoutCompletePage backed by the current driver."""
    return CheckoutCompletePage(driver)


# ---------------------------------------------------------------------------
# Convenience: logged-in session fixtures
# ---------------------------------------------------------------------------

@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """
    Driver that has already authenticated as standard_user.
    Lands on the inventory page after setup.
    """
    lp = LoginPage(driver)
    lp.login(Config.STANDARD_USER, Config.DEFAULT_PASSWORD)
    return driver


@pytest.fixture(scope="function")
def logged_in_inventory(logged_in_driver):
    """InventoryPage for an already authenticated session."""
    return InventoryPage(logged_in_driver)
