import pytest

from pages.testsheepnz.calculate_page import CalculatePage


class TestCalculate:
    @pytest.mark.parametrize(
        'first, second, expected',
        [
            pytest.param(5, 5, '10', id='add_two_positive_numbers'),
            pytest.param(0, 0, '0', id='add_two_zero_numbers'),
            pytest.param(-1, 3, '2', id='add_negative_and_positive_numbers'),
            pytest.param(100, 50, '150', id='add_two_big_positive_numbers'),
            pytest.param(-3, -2, '-5', id='add_two_negative_numbers'),
            pytest.param(-300, -70, '-370', id='add_two_big_negative_numbers'),
            pytest.param(5.5, 5, '10.5', id='add_decimal_and_positive_numbers'),
            pytest.param(3.5, 1.5, '5', id='add_decimal_and_decimal_positive_numbers'),
            pytest.param(-3.2, 1.5, '-1.7000000000000002', id='add_decimal_and_negative_numbers'),
            pytest.param(3, 7, '10', id='commutative_order_a_plus_b'),
            pytest.param(7, 3, '10', id='commutative_order_b_plus_a'),
            pytest.param(999999999, 1, '1000000000', id='add_very_large_and_small_positive'),
            pytest.param(-999999999, 1, '-999999998', id='add_very_large_negative_and_small_positive'),
            pytest.param(-0, 5, '5', id='add_negative_zero_and_positive'),
            pytest.param(0.0001, 0.0002, '0.00030000000000000003', id='add_small_decimals'),
            pytest.param(0.1, 0.2, '0.30000000000000004', id='add_floating_point_precision_case'),
        ],
    )
    def test_add(self, driver, first, second, expected):
        calculate_page = CalculatePage(driver)
        calculate_page.page_load()
        calculate_page.type_first_number(first)
        calculate_page.type_second_number(second)
        calculate_page.click_calculate_button()
        assert calculate_page.get_answer() == expected
