from behave import given, when, then
from selenium import webdriver
from features.pages.login_page import LoginPage

@given('user is on SauceDemo login page')
def step_open_login(context):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    context.login_page = LoginPage(context.driver)
    context.login_page.open()

@when('user enters valid username and password')
def step_do_login(context):
    context.login_page.login("standard_user", "secret_sauce")

@then('user should be redirected to inventory page')
def step_verify_login(context):
    current_url = context.driver.current_url
    assert "inventory.html" in current_url, f"Expected inventory page, but got: {current_url}"
    context.driver.quit()