"""
LoginPage — Page Object for https://www.saucedemo.com/ (login screen).
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates all interactions on the Sauce Demo login page."""

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON   = (By.ID, "login-button")
    ERROR_MESSAGE  = (By.CSS_SELECTOR, "[data-test='error']")
    ERROR_CLOSE    = (By.CLASS_NAME, "error-button")

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def navigate(self) -> None:
        """Open the SauceDemo base URL."""
        self.open()

    def enter_username(self, username: str) -> None:
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password: str) -> None:
        self.type_text(self.PASSWORD_INPUT, password)

    def click_login(self) -> None:
        self.click(self.LOGIN_BUTTON)

    def login(self, username: str, password: str) -> None:
        """Full login flow: navigate → enter credentials → click login."""
        self.navigate()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        """Return the text of the login error banner."""
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Return True if the error container is visible."""
        return self.is_element_visible(self.ERROR_MESSAGE)

    def close_error(self) -> None:
        """Click the X button to dismiss the error message."""
        self.click(self.ERROR_CLOSE)

    def is_login_page_displayed(self) -> bool:
        """Return True if the login button is visible (we are on the login page)."""
        return self.is_element_visible(self.LOGIN_BUTTON)
