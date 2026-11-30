# level_0_non_tech/case_1_discount_calculator/tests.py

from main import calculate_discount, calculate_final_price


def test_discount_amount():
    assert calculate_discount(100000, 10) == 10000


def test_final_price():
    assert calculate_final_price(100000, 10) == 90000