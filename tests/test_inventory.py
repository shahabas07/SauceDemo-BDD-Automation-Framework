"""
Pytest tests for Inventory page functionality.
"""

import pytest
from pages.inventory_page import InventoryPage
from utils.config import Config


class TestInventory:
    """Test suite for the SauceDemo inventory/products page."""

    def test_inventory_page_title(self, logged_in_inventory):
        """Page title should read 'Products'."""
        assert logged_in_inventory.get_page_title() == "Products"

    def test_six_products_displayed(self, logged_in_inventory):
        """Exactly 6 products should be visible on the inventory page."""
        names = logged_in_inventory.get_all_product_names()
        assert len(names) == 6, f"Expected 6 products, got {len(names)}"

    def test_product_prices_are_positive(self, logged_in_inventory):
        """All displayed prices should be positive numbers."""
        prices = logged_in_inventory.get_all_product_prices()
        assert all(p > 0 for p in prices), f"Non-positive price found: {prices}"

    def test_sort_a_to_z(self, logged_in_inventory):
        """Sort by A→Z and verify alphabetical ascending order."""
        logged_in_inventory.sort_products("az")
        names = logged_in_inventory.get_all_product_names()
        assert names == sorted(names), f"Not sorted A→Z: {names}"

    def test_sort_z_to_a(self, logged_in_inventory):
        """Sort by Z→A and verify alphabetical descending order."""
        logged_in_inventory.sort_products("za")
        names = logged_in_inventory.get_all_product_names()
        assert names == sorted(names, reverse=True), f"Not sorted Z→A: {names}"

    def test_sort_price_low_to_high(self, logged_in_inventory):
        """Sort by price low→high and verify ascending numeric order."""
        logged_in_inventory.sort_products("lohi")
        prices = logged_in_inventory.get_all_product_prices()
        assert prices == sorted(prices), f"Not sorted low→high: {prices}"

    def test_sort_price_high_to_low(self, logged_in_inventory):
        """Sort by price high→low and verify descending numeric order."""
        logged_in_inventory.sort_products("hilo")
        prices = logged_in_inventory.get_all_product_prices()
        assert prices == sorted(prices, reverse=True), f"Not sorted high→low: {prices}"

    def test_add_single_item_to_cart(self, logged_in_inventory):
        """Adding one product increments cart badge to 1."""
        logged_in_inventory.add_first_product()
        assert logged_in_inventory.get_cart_count() == 1

    def test_add_specific_product_by_name(self, logged_in_inventory):
        """Adding 'Sauce Labs Backpack' increments cart badge to 1."""
        logged_in_inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
        assert logged_in_inventory.get_cart_count() == 1

    def test_add_multiple_products(self, logged_in_inventory):
        """Adding all products fills cart with 6 items."""
        total = logged_in_inventory.add_all_products_to_cart()
        assert logged_in_inventory.get_cart_count() == total

    def test_remove_product_from_inventory(self, logged_in_inventory):
        """Removing a product resets cart badge to 0."""
        logged_in_inventory.add_product_to_cart_by_name("Sauce Labs Backpack")
        assert logged_in_inventory.get_cart_count() == 1
        logged_in_inventory.remove_product_from_cart_by_name("Sauce Labs Backpack")
        assert logged_in_inventory.get_cart_count() == 0

    def test_cart_badge_absent_when_empty(self, logged_in_inventory):
        """Cart badge should not be displayed when no items are in the cart."""
        assert logged_in_inventory.get_cart_count() == 0

    def test_navigate_to_cart_from_inventory(self, logged_in_driver):
        """Clicking cart icon navigates to the cart page."""
        inv = InventoryPage(logged_in_driver)
        inv.go_to_cart()
        assert "cart" in logged_in_driver.current_url
