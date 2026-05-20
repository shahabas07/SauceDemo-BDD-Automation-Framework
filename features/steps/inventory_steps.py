"""
Step definitions for inventory.feature
"""

from behave import given, when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import Config


@given('I am logged in as "{username}"')
def step_login_as_user(context, username):
    context.login_page = LoginPage(context.driver)
    context.inventory_page = InventoryPage(context.driver)
    context.login_page.login(username, Config.DEFAULT_PASSWORD)
    assert context.inventory_page.is_on_inventory_page(), \
        "Login failed — inventory page not displayed"


@then('I should see the product list')
def step_see_product_list(context):
    assert context.inventory_page.is_on_inventory_page(), \
        "Product list is not visible"


@then('there should be at least {count:d} product visible')
def step_at_least_n_products(context, count):
    names = context.inventory_page.get_all_product_names()
    assert len(names) >= count, \
        f"Expected at least {count} products but found {len(names)}"


@when('I sort products by "{sort_option}"')
def step_sort_products(context, sort_option):
    context.inventory_page.sort_products(sort_option)


@then('the products should be sorted alphabetically in ascending order')
def step_sorted_a_to_z(context):
    names = context.inventory_page.get_all_product_names()
    assert names == sorted(names), \
        f"Products not sorted A→Z. Got: {names}"


@then('the products should be sorted alphabetically in descending order')
def step_sorted_z_to_a(context):
    names = context.inventory_page.get_all_product_names()
    assert names == sorted(names, reverse=True), \
        f"Products not sorted Z→A. Got: {names}"


@then('the products should be sorted by price in ascending order')
def step_sorted_price_low_to_high(context):
    prices = context.inventory_page.get_all_product_prices()
    assert prices == sorted(prices), \
        f"Products not sorted low→high. Got: {prices}"


@then('the products should be sorted by price in descending order')
def step_sorted_price_high_to_low(context):
    prices = context.inventory_page.get_all_product_prices()
    assert prices == sorted(prices, reverse=True), \
        f"Products not sorted high→low. Got: {prices}"


@when('I add the first product to the cart')
def step_add_first_product(context):
    context.first_product_name = context.inventory_page.add_first_product()


@when('I add "{product_name}" to the cart')
def step_add_named_product(context, product_name):
    context.inventory_page.add_product_to_cart_by_name(product_name)


@then('the cart badge should show "{expected_count}"')
def step_cart_badge_count(context, expected_count):
    actual = context.inventory_page.get_cart_count()
    assert str(actual) == expected_count, \
        f"Expected cart badge '{expected_count}' but got '{actual}'"


@then('the cart badge should not be visible')
def step_cart_badge_not_visible(context):
    count = context.inventory_page.get_cart_count()
    assert count == 0, f"Expected cart badge to be hidden but count is {count}"


@when('I remove "{product_name}" from the inventory page')
def step_remove_named_product_inventory(context, product_name):
    context.inventory_page.remove_product_from_cart_by_name(product_name)
