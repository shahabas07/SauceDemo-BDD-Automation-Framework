"""
Pytest tests for the Shopping Cart page.
"""

import pytest
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from utils.config import Config


class TestCart:
    """Test suite for the SauceDemo cart page."""

    def test_cart_is_empty_on_login(self, logged_in_driver):
        """Fresh session: cart should contain no items."""
        inv = InventoryPage(logged_in_driver)
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        assert cart.is_cart_empty(), "Expected empty cart after fresh login"

    def test_added_item_appears_in_cart(self, logged_in_driver):
        """Item added from inventory should appear in the cart."""
        inv = InventoryPage(logged_in_driver)
        inv.add_product_to_cart_by_name("Sauce Labs Backpack")
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        assert cart.is_item_in_cart("Sauce Labs Backpack"), \
            "Added item not found in cart"

    def test_cart_shows_correct_item_count(self, logged_in_driver):
        """Cart page should reflect the number of items added."""
        inv = InventoryPage(logged_in_driver)
        inv.add_product_to_cart_by_name("Sauce Labs Backpack")
        inv.add_product_to_cart_by_name("Sauce Labs Bike Light")
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        assert cart.get_item_count() == 2

    def test_cart_item_price_is_positive(self, logged_in_driver):
        """Prices shown in the cart must be positive numbers."""
        inv = InventoryPage(logged_in_driver)
        inv.add_product_to_cart_by_name("Sauce Labs Backpack")
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        prices = cart.get_cart_item_prices()
        assert all(p > 0 for p in prices), f"Non-positive price in cart: {prices}"

    def test_remove_item_from_cart(self, logged_in_driver):
        """Removing an item empties the cart."""
        inv = InventoryPage(logged_in_driver)
        inv.add_product_to_cart_by_name("Sauce Labs Backpack")
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        cart.remove_item_by_name("Sauce Labs Backpack")
        assert cart.is_cart_empty(), "Cart should be empty after removal"

    def test_continue_shopping_returns_to_inventory(self, logged_in_driver):
        """'Continue Shopping' navigates back to inventory."""
        inv = InventoryPage(logged_in_driver)
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        cart.click_continue_shopping()
        assert "inventory" in logged_in_driver.current_url

    def test_checkout_button_navigates_to_checkout(self, logged_in_driver):
        """'Checkout' button from cart navigates to checkout step one."""
        inv = InventoryPage(logged_in_driver)
        inv.add_product_to_cart_by_name("Sauce Labs Backpack")
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        cart.click_checkout()
        assert "checkout-step-one" in logged_in_driver.current_url

    def test_multiple_removes_empties_cart(self, logged_in_driver):
        """Removing all individually added items results in empty cart."""
        inv = InventoryPage(logged_in_driver)
        inv.add_product_to_cart_by_name("Sauce Labs Backpack")
        inv.add_product_to_cart_by_name("Sauce Labs Bike Light")
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        cart.remove_item_by_name("Sauce Labs Backpack")
        cart.remove_item_by_name("Sauce Labs Bike Light")
        assert cart.is_cart_empty()

    def test_cart_page_title(self, logged_in_driver):
        """Cart page title should be 'Your Cart'."""
        inv = InventoryPage(logged_in_driver)
        inv.go_to_cart()
        cart = CartPage(logged_in_driver)
        assert cart.get_page_title() == "Your Cart"
