"""
Pytest tests for Login functionality.
Complements the BDD layer with direct Pytest assertions for completeness.
"""

import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import Config


class TestLogin:
    """Test suite for SauceDemo login page."""

    def test_successful_login(self, driver):
        """Standard user can log in with valid credentials."""
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        login_page.login(Config.STANDARD_USER, Config.DEFAULT_PASSWORD)
        assert inventory_page.is_on_inventory_page(), \
            "Expected to land on inventory page after login"

    def test_login_page_url(self, driver):
        """Login page is accessible at the base URL."""
        login_page = LoginPage(driver)
        login_page.navigate()
        assert Config.BASE_URL in driver.current_url, \
            f"Unexpected URL: {driver.current_url}"

    def test_login_title(self, driver):
        """Browser tab title is 'Swag Labs' on the login page."""
        login_page = LoginPage(driver)
        login_page.navigate()
        assert "Swag Labs" in driver.title

    def test_locked_out_user_shows_error(self, driver):
        """Locked out user receives an appropriate error message."""
        login_page = LoginPage(driver)
        login_page.login(Config.LOCKED_OUT_USER, Config.DEFAULT_PASSWORD)
        assert login_page.is_error_displayed()
        assert "locked out" in login_page.get_error_message().lower()

    def test_invalid_username_shows_error(self, driver):
        """Invalid username shows credential mismatch error."""
        login_page = LoginPage(driver)
        login_page.login("bad_user", Config.DEFAULT_PASSWORD)
        assert login_page.is_error_displayed()
        assert "do not match" in login_page.get_error_message().lower()

    def test_invalid_password_shows_error(self, driver):
        """Invalid password shows credential mismatch error."""
        login_page = LoginPage(driver)
        login_page.login(Config.STANDARD_USER, "wrong_password")
        assert login_page.is_error_displayed()
        assert "do not match" in login_page.get_error_message().lower()

    def test_empty_username_shows_error(self, driver):
        """Empty username triggers 'Username is required' error."""
        login_page = LoginPage(driver)
        login_page.login("", Config.DEFAULT_PASSWORD)
        assert login_page.is_error_displayed()
        assert "username is required" in login_page.get_error_message().lower()

    def test_empty_password_shows_error(self, driver):
        """Empty password triggers 'Password is required' error."""
        login_page = LoginPage(driver)
        login_page.login(Config.STANDARD_USER, "")
        assert login_page.is_error_displayed()
        assert "password is required" in login_page.get_error_message().lower()

    def test_logout_returns_to_login_page(self, driver):
        """User can log out and is returned to the login page."""
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        login_page.login(Config.STANDARD_USER, Config.DEFAULT_PASSWORD)
        inventory_page.logout()
        assert login_page.is_login_page_displayed(), \
            "Expected login page after logout"

    @pytest.mark.parametrize("username,password,expected_error", [
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
        ("", "secret_sauce", "Username is required"),
        ("locked_out_user", "secret_sauce", "locked out"),
    ])
    def test_login_error_scenarios(self, driver, username, password, expected_error):
        """Parametrised: various bad login attempts produce relevant errors."""
        login_page = LoginPage(driver)
        login_page.login(username, password)
        assert login_page.is_error_displayed()
        assert expected_error.lower() in login_page.get_error_message().lower(), \
            f"Expected '{expected_error}' in error message"
