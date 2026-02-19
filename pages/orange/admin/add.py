from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminAddPage(BasePage):
    ADMIN_PAGE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers"

    def page_load(self):
        self.load(self.ADMIN_PAGE_URL)
