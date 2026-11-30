# level_2_junior_engineer/case_1_cart_system/tests.py

import pytest

from cart import (
    add_item,
    calculate_cart_subtotal,
    calculate_cart_total,
    calculate_discount,
)


def test_add_item():
    cart = []
    add_item(cart, "Mouse", 250000, 2)
    assert len(cart) == 1


def test_invalid_price():
    with pytest.raises(ValueError):
        add_item([], "Mouse", 0, 1)


def test_subtotal():
    cart = []
    add_item(cart, "Mouse", 250000, 2)
    assert calculate_cart_subtotal(cart) == 500000


def test_discount():
    assert calculate_discount(100000, 0.10) == 10000


def test_total():
    cart = []
    add_item(cart, "Mouse", 100000, 1)
    assert calculate_cart_total(cart, 0.10, 0.11) == 99900