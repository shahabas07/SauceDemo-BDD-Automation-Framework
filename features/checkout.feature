# Feature: End-to-End Checkout Flow
# Covers: form validation, order summary, successful order completion

Feature: Checkout Flow
  As a logged-in user
  I want to complete the checkout process
  So that I can purchase the items in my cart

  Background:
    Given I am logged in as "standard_user"
    And I have added "Sauce Labs Backpack" to the cart
    And I am on the cart page

  Scenario: Complete a full checkout successfully
    When I click checkout
    And I fill in checkout info with first name "John", last name "Doe", postal code "12345"
    And I click continue
    Then I should be on the checkout overview page
    When I click finish
    Then I should see the order confirmation message "Thank you for your order!"

  Scenario: Checkout fails when first name is missing
    When I click checkout
    And I fill in checkout info with first name "", last name "Doe", postal code "12345"
    And I click continue
    Then I should see a checkout error containing "First Name is required"

  Scenario: Checkout fails when last name is missing
    When I click checkout
    And I fill in checkout info with first name "John", last name "", postal code "12345"
    And I click continue
    Then I should see a checkout error containing "Last Name is required"

  Scenario: Checkout fails when postal code is missing
    When I click checkout
    And I fill in checkout info with first name "John", last name "Doe", postal code ""
    And I click continue
    Then I should see a checkout error containing "Postal Code is required"

  Scenario: Cancel from checkout step one returns to cart
    When I click checkout
    And I click cancel on checkout step one
    Then I should be on the cart page

  Scenario: Order summary shows correct item and price
    When I click checkout
    And I fill in checkout info with first name "John", last name "Doe", postal code "12345"
    And I click continue
    Then the order summary should contain "Sauce Labs Backpack"
    And the total price should be greater than 0

  Scenario: Back to home after order completion
    When I click checkout
    And I fill in checkout info with first name "Jane", last name "Smith", postal code "67890"
    And I click continue
    And I click finish
    Then I should see the order confirmation message "Thank you for your order!"
    When I click back home
    Then I should be on the inventory page
