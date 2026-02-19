from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CalculatePage(BasePage):
    calculation_page_url = "https://testsheepnz.github.io/BasicCalculator.html"
    first_number = (By.ID, "number1Field")
    second_number = (By.ID, "number2Field")
    calculate_button = (By.ID, "calculateButton")
    answer = (By.ID, "numberAnswerField")

    def page_load(self):
        self.load(self.calculation_page_url)

    def type_first_number(self, number):
        self.bot.type(self.first_number, number)

    def type_second_number(self, number):
        self.bot.type(self.second_number, number)

    def click_calculate_button(self):
        self.bot.click(self.calculate_button)

    def get_answer(self):
        return self.find_element(self.answer).get_attribute("value")
