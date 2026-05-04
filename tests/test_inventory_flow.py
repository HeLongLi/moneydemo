from uuid import uuid4

from playwright.sync_api import Page, expect


def fill_input(page: Page, test_id: str, value: str):
    field = page.get_by_test_id(test_id)
    inner_input = field.locator("input")
    if inner_input.count() > 0:
        inner_input.fill(value)
    else:
        field.fill(value)


def click_nav(page: Page, test_id: str):
    page.get_by_test_id(test_id).click()


def login(page: Page, base_url: str):
    page.goto(f"{base_url}/login")
    fill_input(page, "login-username-input", "admin")
    fill_input(page, "login-password-input", "123456")
    page.get_by_test_id("login-submit-button").click()
    expect(page).to_have_url(f"{base_url}/products")


def select_product(page: Page, select_test_id: str, product_name: str):
    page.get_by_test_id(select_test_id).click()
    page.locator(".el-select-dropdown__item").filter(has_text=product_name).click()


def row_with_text(page: Page, table_test_id: str, text: str):
    return page.get_by_test_id(table_test_id).locator("tbody tr").filter(has_text=text).first


def test_complete_inventory_flow(page: Page, base_url: str):
    product_suffix = uuid4().hex[:8]
    product_name = f"自动化商品{product_suffix}"
    sku = f"SKU-AUTO-{product_suffix}"

    login(page, base_url)

    fill_input(page, "product-name-input", product_name)
    fill_input(page, "product-sku-input", sku)
    fill_input(page, "product-category-input", "自动化分类")
    fill_input(page, "product-unit-input", "件")
    fill_input(page, "product-stock-input", "0")
    page.get_by_test_id("product-create-button").click()

    expect(page.get_by_text("商品新增成功")).to_be_visible()

    fill_input(page, "product-keyword-input", sku)
    page.get_by_test_id("product-search-button").click()

    product_row = row_with_text(page, "product-table", sku)
    expect(product_row).to_contain_text(product_name)
    expect(product_row).to_contain_text(sku)

    click_nav(page, "nav-purchases")
    expect(page.get_by_test_id("page-title")).to_contain_text("采购入库")
    select_product(page, "purchase-product-select", product_name)
    fill_input(page, "purchase-quantity-input", "100")
    fill_input(page, "purchase-remark-input", "自动化采购入库")
    page.get_by_test_id("purchase-submit-button").click()

    expect(page.get_by_text("采购成功")).to_be_visible()

    click_nav(page, "nav-inventory")
    expect(page.get_by_test_id("page-title")).to_contain_text("库存查询")
    fill_input(page, "inventory-keyword-input", sku)
    page.get_by_test_id("inventory-search-button").click()

    inventory_row_after_purchase = row_with_text(page, "inventory-table", sku)
    expect(inventory_row_after_purchase).to_contain_text(product_name)
    expect(inventory_row_after_purchase).to_contain_text("100")

    click_nav(page, "nav-sales")
    expect(page.get_by_test_id("page-title")).to_contain_text("销售出库")
    select_product(page, "sale-product-select", product_name)
    fill_input(page, "sale-quantity-input", "20")
    fill_input(page, "sale-remark-input", "自动化销售出库")
    page.get_by_test_id("sale-submit-button").click()

    expect(page.get_by_text("销售成功")).to_be_visible()

    click_nav(page, "nav-inventory")
    expect(page.get_by_test_id("page-title")).to_contain_text("库存查询")
    fill_input(page, "inventory-keyword-input", sku)
    page.get_by_test_id("inventory-search-button").click()

    inventory_row_after_sale = row_with_text(page, "inventory-table", sku)
    expect(inventory_row_after_sale).to_contain_text(product_name)
    expect(inventory_row_after_sale).to_contain_text("80")
