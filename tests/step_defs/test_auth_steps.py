from playwright.sync_api import Page, expect
from pytest_bdd import scenarios, given, when, then, parsers

scenarios("auth.feature")


@given("I am on the login page")
def open_login_page(page: Page, base_url: str) -> None:
    page.goto(base_url, wait_until="domcontentloaded")


@when(parsers.parse('I sign in with username "{username}" and password "{password}"'))
def sign_in(page: Page, username: str, password: str) -> None:
    page.locator('[data-test="username"]').fill(username)
    page.locator('[data-test="password"]').fill(password)
    page.locator('[data-test="login-button"]').click()


@then("I should be redirected to the inventory page")
def verify_inventory_redirect(page: Page) -> None:
    expect(page).to_have_url(r"https://www\.saucedemo\.com/inventory\.html")


@then(parsers.parse('I should see the error message "{expected_text}"'))
def verify_error_message(page: Page, expected_text: str) -> None:
    banner = page.locator('[data-test="error"]')
    expect(banner).to_be_visible()
    expect(banner).to_contain_text(expected_text)
