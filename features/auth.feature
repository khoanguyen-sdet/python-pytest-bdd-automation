@smoke
Feature: User Authentication
  As a registered customer
  I want to sign in to the storefront
  So that I can browse products and manage my cart

  Scenario: Successful login with standard credentials
    Given I am on the login page
    When I sign in with username "standard_user" and password "secret_sauce"
    Then I should be redirected to the inventory page

  Scenario: Locked out user sees an error banner
    Given I am on the login page
    When I sign in with username "locked_out_user" and password "secret_sauce"
    Then I should see the error message "Sorry, this user has been locked out."
