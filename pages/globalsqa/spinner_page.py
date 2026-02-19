from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SpinnerPage(BasePage):
    calculation_page_url = "https://www.globalsqa.com/demo-site/spinner/"
    simple_spinner_column = (By.ID, "Simple Spinner")
    value = (By.ID, "spinner")
    get_value_button = (By.ID, "getvalue")
    simple_spinner_iframe = (By.CSS_SELECTOR, 'div[rel-title="Simple Spinner"] .demo-frame')

    def page_load(self):
        self.load(self.calculation_page_url)

    def click_simple_spinner_column(self):
        self.bot.click(self.simple_spinner_column)

    def switch_to_simple_spinner_iframe_content(self):
        self.switch_to_frame(self.simple_spinner_iframe)

    def type_value(self, number):
        self.bot.type(self.value, number)

    def click_get_value_button(self):
        self.bot.click(self.get_value_button)

    def get_alert_value(self) -> str | None:
        return self.get_alert_text()

    def click_ok_alert_popup(self):
        self.alert_handler()
