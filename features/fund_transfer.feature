Feature: SauceDemo Login

Scenario: Successful login
  Given user is on SauceDemo login page
  When user enters valid username and password
  Then user should be redirected to inventory page