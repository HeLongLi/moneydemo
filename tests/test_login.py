from playwright.sync_api import Page, expect


def fill_input(page: Page, test_id: str, value: str):
    field = page.get_by_test_id(test_id)
    inner_input = field.locator("input")
    if inner_input.count() > 0:
        inner_input.fill(value)
    else:
        field.fill(value)


def test_login_success(page: Page, base_url: str):
    page.goto(f"{base_url}/login")

    fill_input(page, "login-username-input", "admin")
    fill_input(page, "login-password-input", "123456")
    page.get_by_test_id("login-submit-button").click()

    expect(page).to_have_url(f"{base_url}/products")
    expect(page.get_by_test_id("page-title")).to_contain_text("商品管理")
