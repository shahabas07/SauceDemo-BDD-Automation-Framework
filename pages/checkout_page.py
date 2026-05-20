"""
CheckoutPage — covers both checkout step one (personal info) and
step two (order overview) on SauceDemo.
URLs:
  Step 1: https://www.saucedemo.com/checkout-step-one.html
  Step 2: https://www.saucedemo.com/checkout-step-two.html
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Covers Checkout Step One (personal details) and Step Two (overview)."""

    # ------------------------------------------------------------------
    # Step One Locators
    # ------------------------------------------------------------------
    FIRST_NAME_INPUT  = (By.ID, "first-name")
    LAST_NAME_INPUT   = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON   = (By.ID, "continue")
    CANCEL_BUTTON     = (By.ID, "cancel")
    ERROR_MESSAGE     = (By.CSS_SELECTOR, "[data-test='error']")

    # ------------------------------------------------------------------
    # Step Two Locators
    # ------------------------------------------------------------------
    SUMMARY_ITEM_NAMES    = (By.CLASS_NAME, "inventory_item_name")
    SUMMARY_ITEM_PRICES   = (By.CLASS_NAME, "inventory_item_price")
    SUMMARY_SUBTOTAL      = (By.CLASS_NAME, "summary_subtotal_label")
    SUMMARY_TAX           = (By.CLASS_NAME, "summary_tax_label")
    SUMMARY_TOTAL         = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON         = (By.ID, "finish")
    BACK_BUTTON           = (By.ID, "back-to-products")
    PAGE_TITLE            = (By.CLASS_NAME, "title")

    # ------------------------------------------------------------------
    # Step One — Actions & Queries
    # ------------------------------------------------------------------

    def enter_first_name(self, first_name: str) -> None:
        self.type_text(self.FIRST_NAME_INPUT, first_name)

    def enter_last_name(self, last_name: str) -> None:
        self.type_text(self.LAST_NAME_INPUT, last_name)

    def enter_postal_code(self, postal_code: str) -> None:
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    def fill_checkout_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Fill all checkout personal information fields."""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    def click_continue(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    def click_cancel(self) -> None:
        self.click(self.CANCEL_BUTTON)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        return self.is_element_visible(self.ERROR_MESSAGE)

    def complete_step_one(self, first_name: str, last_name: str, postal_code: str) -> None:
        """Fill form and continue to step two."""
        self.fill_checkout_info(first_name, last_name, postal_code)
        self.click_continue()

    # ------------------------------------------------------------------
    # Step Two — Queries
    # ------------------------------------------------------------------

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def get_summary_item_names(self) -> list[str]:
        elements = self.find_elements(self.SUMMARY_ITEM_NAMES)
        return [el.text for el in elements]

    def get_subtotal(self) -> float:
        raw = self.get_text(self.SUMMARY_SUBTOTAL)
        return float(raw.split("$")[-1])

    def get_tax(self) -> float:
        raw = self.get_text(self.SUMMARY_TAX)
        return float(raw.split("$")[-1])

    def get_total(self) -> float:
        raw = self.get_text(self.SUMMARY_TOTAL)
        return float(raw.split("$")[-1])

    def click_finish(self) -> None:
        self.click(self.FINISH_BUTTON)

    def click_back(self) -> None:
        self.click(self.BACK_BUTTON)
