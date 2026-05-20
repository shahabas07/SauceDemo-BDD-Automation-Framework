"""
CartPage — Page Object for the Shopping Cart page.
URL: https://www.saucedemo.com/cart.html
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    """Encapsulates interactions on the Cart page."""

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    PAGE_TITLE        = (By.CLASS_NAME, "title")
    CART_ITEMS        = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES        = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES       = (By.CLASS_NAME, "inventory_item_price")
    ITEM_QUANTITIES   = (By.CLASS_NAME, "cart_quantity")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON   = (By.ID, "checkout")
    REMOVE_BUTTONS    = (By.CSS_SELECTOR, "[data-test^='remove']")

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def is_on_cart_page(self) -> bool:
        return self.is_element_visible(self.PAGE_TITLE)

    def get_cart_item_names(self) -> list[str]:
        elements = self.find_elements(self.ITEM_NAMES)
        return [el.text for el in elements]

    def get_cart_item_prices(self) -> list[float]:
        elements = self.find_elements(self.ITEM_PRICES)
        return [float(el.text.replace("$", "")) for el in elements]

    def get_item_count(self) -> int:
        """Return the number of line items in the cart."""
        return len(self.find_elements(self.CART_ITEMS))

    def is_item_in_cart(self, item_name: str) -> bool:
        """Return True if the given item name appears in the cart."""
        return item_name in self.get_cart_item_names()

    def is_cart_empty(self) -> bool:
        """Return True when no cart items are present in the DOM."""
        try:
            items = self.driver.find_elements(*self.CART_ITEMS)
            return len(items) == 0
        except Exception:
            return True

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def remove_item_by_name(self, item_name: str) -> None:
        """Click the Remove button for a specific item."""
        safe_name = item_name.lower().replace(" ", "-").replace("(", "").replace(")", "").replace(".", "")
        locator = (By.CSS_SELECTOR, f"[data-test='remove-{safe_name}']")
        self.click(locator)

    def click_continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING)

    def click_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)
