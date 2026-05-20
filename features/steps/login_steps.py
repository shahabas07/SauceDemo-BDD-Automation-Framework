"""
Step definitions for login.feature
"""

from behave import given, when, then
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.config import Config


@given('I am on the SauceDemo login page')
def step_open_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.navigate()


@when('I enter username "{username}"')
def step_enter_username(context, username):
    context.login_page.enter_username(username)


@when('I enter password "{password}"')
def step_enter_password(context, password):
    context.login_page.enter_password(password)


@when('I click the login button')
def step_click_login(context):
    context.login_page.click_login()


@then('I should be redirected to the inventory page')
def step_check_inventory_page(context):
    context.inventory_page = InventoryPage(context.driver)
    assert context.inventory_page.is_on_inventory_page(), \
        f"Expected inventory page but got: {context.driver.current_url}"


@then('the page title should be "{expected_title}"')
def step_check_page_title(context, expected_title):
    actual = context.inventory_page.get_page_title()
    assert actual == expected_title, \
        f"Expected page title '{expected_title}' but got '{actual}'"


@then('I should see an error message containing "{expected_text}"')
def step_check_error_message(context, expected_text):
    assert context.login_page.is_error_displayed(), \
        "Expected an error message but none was displayed"
    actual = context.login_page.get_error_message()
    assert expected_text.lower() in actual.lower(), \
        f"Expected error to contain '{expected_text}' but got '{actual}'"


@when('I logout from the application')
def step_logout(context):
    context.inventory_page = InventoryPage(context.driver)
    context.inventory_page.logout()


@then('I should be on the login page')
def step_check_login_page(context):
    assert context.login_page.is_login_page_displayed(), \
        "Expected to be on the login page but login button is not visible"
