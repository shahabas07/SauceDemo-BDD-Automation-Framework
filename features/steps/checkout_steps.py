"""
Step definitions for checkout.feature
"""

from behave import given, when, then
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_complete_page import CheckoutCompletePage
from pages.inventory_page import InventoryPage
from utils.config import Config


@given('I have added "{product_name}" to the cart')
def step_add_product_to_cart(context, product_name):
    context.inventory_page.add_product_to_cart_by_name(product_name)


@given('I am on the cart page')
def step_navigate_to_cart_given(context):
    context.inventory_page.go_to_cart()
    context.cart_page = CartPage(context.driver)


@when('I fill in checkout info with first name "{first_name}", last name "{last_name}", postal code "{postal_code}"')
def step_fill_checkout_info(context, first_name, last_name, postal_code):
    context.checkout_page = CheckoutPage(context.driver)
    context.checkout_page.fill_checkout_info(first_name, last_name, postal_code)


@when('I click continue')
def step_click_continue(context):
    if not hasattr(context, 'checkout_page'):
        context.checkout_page = CheckoutPage(context.driver)
    context.checkout_page.click_continue()


@then('I should be on the checkout overview page')
def step_on_checkout_overview(context):
    assert "checkout-step-two" in context.driver.current_url, \
        f"Expected checkout step-two page but got: {context.driver.current_url}"


@when('I click finish')
def step_click_finish(context):
    if not hasattr(context, 'checkout_page'):
        context.checkout_page = CheckoutPage(context.driver)
    context.checkout_page.click_finish()


@then('I should see the order confirmation message "{expected_text}"')
def step_order_confirmation(context, expected_text):
    context.complete_page = CheckoutCompletePage(context.driver)
    actual = context.complete_page.get_confirmation_header()
    assert expected_text.lower() in actual.lower(), \
        f"Expected confirmation '{expected_text}' but got '{actual}'"


@then('I should see a checkout error containing "{expected_text}"')
def step_checkout_error(context, expected_text):
    if not hasattr(context, 'checkout_page'):
        context.checkout_page = CheckoutPage(context.driver)
    assert context.checkout_page.is_error_displayed(), \
        "Expected a checkout error but none was displayed"
    actual = context.checkout_page.get_error_message()
    assert expected_text.lower() in actual.lower(), \
        f"Expected error '{expected_text}' but got '{actual}'"


@when('I click cancel on checkout step one')
def step_click_cancel(context):
    if not hasattr(context, 'checkout_page'):
        context.checkout_page = CheckoutPage(context.driver)
    context.checkout_page.click_cancel()


@then('I should be on the cart page')
def step_on_cart_page(context):
    assert "cart" in context.driver.current_url, \
        f"Expected cart page but got: {context.driver.current_url}"


@then('the order summary should contain "{item_name}"')
def step_order_summary_contains(context, item_name):
    if not hasattr(context, 'checkout_page'):
        context.checkout_page = CheckoutPage(context.driver)
    items = context.checkout_page.get_summary_item_names()
    assert item_name in items, \
        f"Expected '{item_name}' in summary but got: {items}"


@then('the total price should be greater than {min_price:f}')
def step_total_price_greater(context, min_price):
    if not hasattr(context, 'checkout_page'):
        context.checkout_page = CheckoutPage(context.driver)
    total = context.checkout_page.get_total()
    assert total > min_price, \
        f"Expected total > {min_price} but got {total}"


@when('I click back home')
def step_click_back_home(context):
    if not hasattr(context, 'complete_page'):
        context.complete_page = CheckoutCompletePage(context.driver)
    context.complete_page.click_back_home()
