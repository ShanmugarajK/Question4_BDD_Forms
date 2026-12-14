Feature: Login and registration forms
  As a visitor to QA Practice Hub
  I want to validate login and registration form behavior
  So that form interactions and validation work as expected

  Background:
    Given the Forms page is open

  Scenario: Both form sections are displayed
    Then I should see the "Login Form" and "Registration Form" sections

  Scenario Outline: Login feedback matches the submitted credentials
    When I fill the "login" form with
      | field    | value      |
      | username | <username> |
      | password | <password> |
    And I submit the "login" form
    Then the "login" form feedback should contain "<feedback>"

    Examples:
      | username | password    | feedback            |
      | tester   | password123 | Login successful!   |
      | wrong    | invalid     | Invalid credentials |

  Scenario: Login rejects an empty username
    When I fill the "login" form with
      | field    | value       |
      | username |             |
      | password | password123 |
    And I submit the "login" form
    Then the "username" field on the "login" form should be invalid

  Scenario: Login password visibility can be toggled
    When I fill the "login" form with
      | field    | value       |
      | password | password123 |
    And I toggle visibility of the "password" field on the "login" form
    Then the "password" field on the "login" form should be "visible"

  Scenario: Registration rejects an invalid email
    When I fill the "registration" form with
      | field      | value        |
      | first name | Taylor       |
      | last name  | Tester       |
      | email      | not-an-email |
      | country    | India        |
    Then the "email" field on the "registration" form should be invalid

  Scenario: Registration succeeds with valid details
    When I fill the "registration" form with
      | field      | value              |
      | first name | Taylor             |
      | last name  | Tester             |
      | email      | taylor@example.com |
      | country    | India              |
    And I submit the "registration" form
    Then the "registration" form feedback should contain "Registration successful"
    And I clear the "registration" form
    Then all fields on the "registration" form should be empty or unselected
