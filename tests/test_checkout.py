"""
Pytest tests for the end-to-end Checkout flow.
"""

import pytest
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_complete_page import CheckoutCompletePage
from utils.config import Config


class TestCheckout:
    """Test suite for the SauceDemo checkout flow."""

    # ------------------------------------------------------------------
    # Helper: add item and navigate to checkout step one
    # ------------------------------------------------------------------
    def _reach_step_one(self, driver, product="Sauce Labs Backpack"):
        inv = InventoryPage(driver)
        inv.add_product_to_cart_by_name(product)
        inv.go_to_cart()
        CartPage(driver).click_checkout()
        return CheckoutPage(driver)

    # ------------------------------------------------------------------
    # Step One — form tests
    # ------------------------------------------------------------------

    def test_checkout_step_one_url(self, logged_in_driver):
        """Checkout step one URL contains 'checkout-step-one'."""
        checkout = self._reach_step_one(logged_in_driver)
        assert checkout.wait_for_url_contains("checkout-step-one")

    def test_complete_step_one_navigates_to_step_two(self, logged_in_driver):
        """Completing step one form navigates to the overview page."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        assert checkout.wait_for_url_contains("checkout-step-two")

    def test_empty_first_name_shows_error(self, logged_in_driver):
        """Missing first name triggers a validation error."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("", "Doe", "12345")
        assert checkout.is_error_displayed()
        assert "first name" in checkout.get_error_message().lower()

    def test_empty_last_name_shows_error(self, logged_in_driver):
        """Missing last name triggers a validation error."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "", "12345")
        assert checkout.is_error_displayed()
        assert "last name" in checkout.get_error_message().lower()

    def test_empty_postal_code_shows_error(self, logged_in_driver):
        """Missing postal code triggers a validation error."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "")
        assert checkout.is_error_displayed()
        assert "postal code" in checkout.get_error_message().lower()

    def test_cancel_step_one_returns_to_cart(self, logged_in_driver):
        """Cancelling from step one returns to the cart page."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.click_cancel()
        assert checkout.wait_for_url_contains("cart")

    # ------------------------------------------------------------------
    # Step Two — overview tests
    # ------------------------------------------------------------------

    def test_step_two_page_title(self, logged_in_driver):
        """Step two page title should be 'Checkout: Overview'."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        assert checkout.get_page_title() == "Checkout: Overview"

    def test_item_appears_in_overview(self, logged_in_driver):
        """Product added to cart appears in the checkout overview."""
        product = "Sauce Labs Backpack"
        checkout = self._reach_step_one(logged_in_driver, product)
        checkout.complete_step_one("John", "Doe", "12345")
        assert product in checkout.get_summary_item_names()

    def test_subtotal_positive(self, logged_in_driver):
        """Subtotal in checkout overview should be a positive value."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        assert checkout.get_subtotal() > 0

    def test_total_equals_subtotal_plus_tax(self, logged_in_driver):
        """Total must equal subtotal + tax (within floating-point tolerance)."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        subtotal = checkout.get_subtotal()
        tax = checkout.get_tax()
        total = checkout.get_total()
        assert abs(total - (subtotal + tax)) < 0.01, \
            f"Total {total} ≠ Subtotal {subtotal} + Tax {tax}"

    # ------------------------------------------------------------------
    # Completion tests
    # ------------------------------------------------------------------

    def test_finish_shows_confirmation(self, logged_in_driver):
        """Clicking Finish shows the 'Thank you for your order!' header."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        checkout.click_finish()
        complete = CheckoutCompletePage(logged_in_driver)
        assert complete.is_order_confirmed()
        assert "thank you" in complete.get_confirmation_header().lower()

    def test_success_image_displayed(self, logged_in_driver):
        """Pony-express image should be visible after order completion."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        checkout.click_finish()
        complete = CheckoutCompletePage(logged_in_driver)
        assert complete.is_success_image_displayed()

    def test_back_home_returns_to_inventory(self, logged_in_driver):
        """'Back Home' button after order completion returns to inventory."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one("John", "Doe", "12345")
        checkout.click_finish()
        complete = CheckoutCompletePage(logged_in_driver)
        complete.click_back_home()
        assert checkout.wait_for_url_contains("inventory")

    @pytest.mark.parametrize("first,last,zip_code,expected_error", [
        ("", "Doe", "12345", "First Name is required"),
        ("John", "", "12345", "Last Name is required"),
        ("John", "Doe", "", "Postal Code is required"),
    ])
    def test_checkout_form_validation_parametrised(
        self, logged_in_driver, first, last, zip_code, expected_error
    ):
        """Parametrised: all missing-field scenarios show correct error."""
        checkout = self._reach_step_one(logged_in_driver)
        checkout.complete_step_one(first, last, zip_code)
        assert checkout.is_error_displayed()
        assert expected_error.lower() in checkout.get_error_message().lower()
