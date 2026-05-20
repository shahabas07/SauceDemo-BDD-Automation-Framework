# Feature: Product Inventory
# Covers: display, sorting, adding to cart

Feature: Inventory Page Functionality
  As a logged-in user
  I want to browse and manage products on the inventory page
  So that I can find and select items to purchase

  Background:
    Given I am logged in as "standard_user"

  Scenario: Inventory page displays products
    Then I should see the product list
    And there should be at least 1 product visible

  Scenario: Products can be sorted from A to Z
    When I sort products by "az"
    Then the products should be sorted alphabetically in ascending order

  Scenario: Products can be sorted from Z to A
    When I sort products by "za"
    Then the products should be sorted alphabetically in descending order

  Scenario: Products can be sorted by price low to high
    When I sort products by "lohi"
    Then the products should be sorted by price in ascending order

  Scenario: Products can be sorted by price high to low
    When I sort products by "hilo"
    Then the products should be sorted by price in descending order

  Scenario: Add a single product to cart
    When I add the first product to the cart
    Then the cart badge should show "1"

  Scenario: Add multiple products to cart
    When I add "Sauce Labs Backpack" to the cart
    And I add "Sauce Labs Bike Light" to the cart
    Then the cart badge should show "2"

  Scenario: Remove a product from inventory page
    When I add "Sauce Labs Backpack" to the cart
    Then the cart badge should show "1"
    When I remove "Sauce Labs Backpack" from the inventory page
    Then the cart badge should not be visible
