from selenium.webdriver.remote.webdriver import WebDriver
from pages.orange.login import LoginPage


class TestShop:
    def test_login_success(self, driver: WebDriver):
        login_page = LoginPage(driver)
        login_page.page_load()
        login_page.type_username("Dawud")
        login_page.type_password("admin123")
        login_page.click_login_button()
        assert login_page.get_dashboard_text() == "Dashboard"


