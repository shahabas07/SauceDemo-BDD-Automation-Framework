"""
InventoryPage — Page Object for the Products / Inventory page.
URL: https://www.saucedemo.com/inventory.html
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Encapsulates interactions on the inventory (products) page."""

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    PAGE_TITLE          = (By.CLASS_NAME, "title")
    BURGER_MENU         = (By.ID, "react-burger-menu-btn")
    SORT_DROPDOWN       = (By.CLASS_NAME, "product_sort_container")
    PRODUCT_ITEMS       = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES       = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES      = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE          = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON           = (By.CLASS_NAME, "shopping_cart_link")
    LOGOUT_LINK         = (By.ID, "logout_sidebar_link")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    REMOVE_BUTTONS      = (By.CSS_SELECTOR, "[data-test^='remove']")

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def is_on_inventory_page(self) -> bool:
        return self.is_element_visible(self.PAGE_TITLE)

    def get_all_product_names(self) -> list[str]:
        elements = self.find_elements(self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def get_all_product_prices(self) -> list[float]:
        elements = self.find_elements(self.PRODUCT_PRICES)
        return [float(el.text.replace("$", "")) for el in elements]

    def get_cart_count(self) -> int:
        """Return the number shown on the cart badge (0 if badge not present)."""
        if self.is_element_visible(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def add_product_to_cart_by_name(self, product_name: str) -> None:
        """Click 'Add to cart' for the item whose name matches product_name."""
        # Build a specific button locator based on the data-test attribute pattern
        safe_name = product_name.lower().replace(" ", "-").replace("(", "").replace(")", "").replace(".", "")
        locator = (By.CSS_SELECTOR, f"[data-test='add-to-cart-{safe_name}']")
        self.click(locator)

    def remove_product_from_cart_by_name(self, product_name: str) -> None:
        """Click 'Remove' for the item whose name matches product_name."""
        safe_name = product_name.lower().replace(" ", "-").replace("(", "").replace(")", "").replace(".", "")
        locator = (By.CSS_SELECTOR, f"[data-test='remove-{safe_name}']")
        self.click(locator)

    def add_first_product(self) -> str:
        """Add the first product to the cart and return its name."""
        name = self.find_elements(self.PRODUCT_NAMES)[0].text
        buttons = self.find_elements(self.ADD_TO_CART_BUTTONS)
        buttons[0].click()
        return name

    def add_all_products_to_cart(self) -> int:
        """Add every product to the cart and return total count added."""
        buttons = self.find_elements(self.ADD_TO_CART_BUTTONS)
        for btn in buttons:
            btn.click()
        return len(buttons)

    def sort_products(self, option_value: str) -> None:
        """
        Select a sort option.
        Valid values: 'az', 'za', 'lohi', 'hilo'
        """
        from selenium.webdriver.support.ui import Select
        dropdown = self.find_visible_element(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(option_value)

    def go_to_cart(self) -> None:
        self.click(self.CART_ICON)

    def open_burger_menu(self) -> None:
        self.click(self.BURGER_MENU)

    def logout(self) -> None:
        self.open_burger_menu()
        self.click(self.LOGOUT_LINK)

    def click_product_name(self, product_name: str) -> None:
        """Click on a product name link to navigate to its detail page."""
        locator = (By.XPATH, f"//div[@class='inventory_item_name' and text()='{product_name}']")
        self.click(locator)
