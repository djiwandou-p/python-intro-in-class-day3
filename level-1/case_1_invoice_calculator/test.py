# level_1_associate_junior/case_1_invoice_calculator/tests.py

from main import (
    calculate_discount,
    calculate_tax,
    calculate_total,
    format_currency,
)


def test_calculate_discount():
    assert calculate_discount(100000, 0.10) == 10000


def test_calculate_tax_after_discount():
    assert calculate_tax(100000, discount=0.10) == 9900


def test_calculate_total():
    assert calculate_total(100000, 0.10, 0.11) == 99900


def test_format_currency_default():
    assert format_currency(100000) == "IDR 100,000"