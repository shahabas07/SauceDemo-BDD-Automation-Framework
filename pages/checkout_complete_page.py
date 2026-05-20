"""
CheckoutCompletePage — Page Object for the order confirmation page.
URL: https://www.saucedemo.com/checkout-complete.html
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutCompletePage(BasePage):
    """Encapsulates the post-checkout success/confirmation page."""

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    COMPLETE_HEADER  = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT    = (By.CLASS_NAME, "complete-text")
    PONY_EXPRESS_IMG = (By.CLASS_NAME, "pony_express")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get_confirmation_header(self) -> str:
        """Return the big 'Thank you for your order!' header text."""
        return self.get_text(self.COMPLETE_HEADER)

    def get_confirmation_text(self) -> str:
        """Return the descriptive confirmation paragraph."""
        return self.get_text(self.COMPLETE_TEXT)

    def is_order_confirmed(self) -> bool:
        """Return True if the confirmation header is visible."""
        return self.is_element_visible(self.COMPLETE_HEADER)

    def is_success_image_displayed(self) -> bool:
        """Return True if the pony-express delivery image is shown."""
        return self.is_element_visible(self.PONY_EXPRESS_IMG)

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def click_back_home(self) -> None:
        """Navigate back to the products listing page."""
        self.click(self.BACK_HOME_BUTTON)
