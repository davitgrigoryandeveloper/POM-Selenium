from pages.globalsqa.spinner_page import SpinnerPage


class TestSpinner:

    def test_add(self, driver):
        spinner_page = SpinnerPage(driver)
        spinner_page.page_load()
        spinner_page.click_simple_spinner_column()
        spinner_page.switch_to_simple_spinner_iframe_content()

        spinner_page.type_value('100')
        spinner_page.click_get_value_button()

        alert_text = spinner_page.get_alert_value()
        try:
            assert alert_text == '100'
        finally:
            spinner_page.click_ok_alert_popup()
