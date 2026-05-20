# Feature: User Authentication
# Covers: login, locked out user, invalid credentials, empty fields

Feature: Login Functionality
  As a user of SauceDemo
  I want to be able to log in to the application
  So that I can access the product inventory

  Background:
    Given I am on the SauceDemo login page

  Scenario: Successful login with valid credentials
    When I enter username "standard_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should be redirected to the inventory page
    And the page title should be "Products"

  Scenario: Login fails with locked out user
    When I enter username "locked_out_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message containing "locked out"

  Scenario: Login fails with invalid username
    When I enter username "invalid_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message containing "Username and password do not match"

  Scenario: Login fails with invalid password
    When I enter username "standard_user"
    And I enter password "wrong_password"
    And I click the login button
    Then I should see an error message containing "Username and password do not match"

  Scenario: Login fails with empty username
    When I enter username ""
    And I enter password "secret_sauce"
    And I click the login button
    Then I should see an error message containing "Username is required"

  Scenario: Login fails with empty password
    When I enter username "standard_user"
    And I enter password ""
    And I click the login button
    Then I should see an error message containing "Password is required"

  Scenario: Successful logout after login
    When I enter username "standard_user"
    And I enter password "secret_sauce"
    And I click the login button
    Then I should be redirected to the inventory page
    When I logout from the application
    Then I should be on the login page
