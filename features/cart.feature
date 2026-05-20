# Feature: Shopping Cart
# Covers: add items, view cart, remove items, continue shopping

Feature: Shopping Cart Functionality
  As a logged-in user
  I want to manage items in my shopping cart
  So that I can review my selections before checkout

  Background:
    Given I am logged in as "standard_user"

  Scenario: Cart is empty on initial login
    When I navigate to the cart page
    Then the cart should be empty

  Scenario: Item added from inventory appears in cart
    When I add "Sauce Labs Backpack" to the cart
    And I navigate to the cart page
    Then the cart should contain "Sauce Labs Backpack"

  Scenario: Multiple items appear in cart
    When I add "Sauce Labs Backpack" to the cart
    And I add "Sauce Labs Bike Light" to the cart
    And I navigate to the cart page
    Then the cart should contain 2 items

  Scenario: Remove item from cart
    When I add "Sauce Labs Backpack" to the cart
    And I navigate to the cart page
    And I remove "Sauce Labs Backpack" from the cart
    Then the cart should be empty

  Scenario: Continue shopping returns to inventory
    When I navigate to the cart page
    And I click continue shopping
    Then I should be on the inventory page

  Scenario: Proceed to checkout from cart
    When I add "Sauce Labs Backpack" to the cart
    And I navigate to the cart page
    And I click checkout
    Then I should be on the checkout information page
