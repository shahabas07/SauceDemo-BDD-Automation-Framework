"""
BasePage — parent class for all Page Objects.
Provides common interaction methods backed by explicit waits only.
"""

import os
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException

from utils.config import Config


class BasePage:
    """
    Base class inherited by all page objects.
    Wraps Selenium interactions with explicit waits and error handling.
    """

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def open(self, url: str = "") -> None:
        """Navigate to a URL. Defaults to BASE_URL if empty."""
        target = url if url else Config.BASE_URL
        self.driver.get(target)

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title

    # ------------------------------------------------------------------
    # Element retrieval (explicit waits)
    # ------------------------------------------------------------------

    def find_element(self, locator: tuple) -> WebElement:
        """Wait for element to be present in DOM and return it."""
        return self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"Element not found with locator: {locator}"
        )

    def find_visible_element(self, locator: tuple) -> WebElement:
        """Wait for element to be visible and return it."""
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Element not visible with locator: {locator}"
        )

    def find_clickable_element(self, locator: tuple) -> WebElement:
        """Wait for element to be clickable and return it."""
        return self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable with locator: {locator}"
        )

    def find_elements(self, locator: tuple) -> list[WebElement]:
        """Wait for at least one element matching locator and return all."""
        self.wait.until(
            EC.presence_of_all_elements_located(locator),
            message=f"No elements found with locator: {locator}"
        )
        return self.driver.find_elements(*locator)

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def click(self, locator: tuple) -> None:
        """Click a clickable element."""
        self.find_clickable_element(locator).click()

    def type_text(self, locator: tuple, text: str) -> None:
        """Clear field and type text into it."""
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Return visible text of an element."""
        return self.find_visible_element(locator).text

    def is_element_visible(self, locator: tuple) -> bool:
        """Return True if element is visible, False otherwise (no exception)."""
        try:
            self.find_visible_element(locator)
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator: tuple) -> bool:
        """Return True if element is present in DOM."""
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, partial_url: str) -> bool:
        """Wait until the current URL contains the given substring."""
        return self.wait.until(
            EC.url_contains(partial_url),
            message=f"URL did not contain '{partial_url}' within timeout."
        )

    def wait_for_element_invisible(self, locator: tuple) -> bool:
        """Wait until element is invisible or absent from DOM."""
        return self.wait.until(
            EC.invisibility_of_element_located(locator),
            message=f"Element still visible: {locator}"
        )

    # ------------------------------------------------------------------
    # Screenshots
    # ------------------------------------------------------------------

    def take_screenshot(self, name: str) -> str:
        """Save a PNG screenshot and return its file path."""
        screenshots_dir = Config.SCREENSHOT_DIR
        os.makedirs(screenshots_dir, exist_ok=True)
        filepath = os.path.join(screenshots_dir, f"{name}.png")
        self.driver.save_screenshot(filepath)
        return filepath
