"""
Step definitions for cart.feature
"""

from behave import given, when, then
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage


@when('I navigate to the cart page')
def step_navigate_to_cart(context):
    context.inventory_page.go_to_cart()
    context.cart_page = CartPage(context.driver)


@then('the cart should be empty')
def step_cart_is_empty(context):
    if not hasattr(context, 'cart_page'):
        context.cart_page = CartPage(context.driver)
    assert context.cart_page.is_cart_empty(), \
        "Expected cart to be empty but it contains items"


@then('the cart should contain "{item_name}"')
def step_cart_contains_item(context, item_name):
    assert context.cart_page.is_item_in_cart(item_name), \
        f"Expected cart to contain '{item_name}' but it does not"


@then('the cart should contain {count:d} items')
def step_cart_item_count(context, count):
    actual = context.cart_page.get_item_count()
    assert actual == count, \
        f"Expected {count} items in cart but found {actual}"


@when('I remove "{item_name}" from the cart')
def step_remove_item_from_cart(context, item_name):
    context.cart_page.remove_item_by_name(item_name)


@when('I click continue shopping')
def step_continue_shopping(context):
    context.cart_page.click_continue_shopping()


@then('I should be on the inventory page')
def step_on_inventory_page(context):
    inv = InventoryPage(context.driver)
    assert inv.is_on_inventory_page(), \
        f"Expected inventory page but got: {context.driver.current_url}"


@when('I click checkout')
def step_click_checkout(context):
    if not hasattr(context, 'cart_page'):
        context.cart_page = CartPage(context.driver)
    context.cart_page.click_checkout()


@then('I should be on the checkout information page')
def step_on_checkout_info(context):
    assert "checkout-step-one" in context.driver.current_url, \
        f"Expected checkout step-one page but got: {context.driver.current_url}"
