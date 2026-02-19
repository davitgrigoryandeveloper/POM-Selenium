from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    SHOP_PAGE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    USERNAME_INPUT = (By.NAME, 'username')
    PASSWORD_INPUT = (By.NAME, 'password')
    LOGIN_BUTTON = (By.CLASS_NAME, 'orangehrm-login-button')
    DASHBOARD_TEXT = (By.CLASS_NAME, 'oxd-topbar-header-breadcrumb-module')

    def page_load(self):
        self.load(self.SHOP_PAGE_URL)

    def type_username(self, username: str) -> None:
        self.bot.type(self.USERNAME_INPUT, username)

    def type_password(self, password: str) -> None:
        self.bot.type(self.PASSWORD_INPUT, password)

    def click_login_button(self) -> None:
        self.bot.click(self.LOGIN_BUTTON)

    def get_dashboard_text(self):
        return self.bot.element_text(self.DASHBOARD_TEXT)