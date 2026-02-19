from time import sleep

import pytest

from pages.authentication.login import ShopPage
from selenium.webdriver.remote.webdriver import WebDriver


class TestShop:
    def test_agg_to_cart(self, driver: WebDriver):
        shop_page = ShopPage(driver)

