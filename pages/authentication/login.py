from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ShopPage(BasePage):
    SHOP_PAGE_URL = "https://automationteststore.com/"
    USER = (By.CSS_SELECTOR, 'username')
    FIRST_ELEMENT = (By.CSS_SELECTOR, 'ul.grid > li:first-of-type > a')

    def page_load(self):
        self.load(self.SHOP_PAGE_URL)

    def click_mens_outerwear(self):
        pass


