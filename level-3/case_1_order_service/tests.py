# level_3_mid_level_engineer/case_1_order_service/tests.py

import pytest

from order_service import (
    OrderItem,
    calculate_order_total,
    percentage_discount,
)


def test_order_total():
    items = [OrderItem("Mouse", 100000, 1)]
    total = calculate_order_total(
        items,
        percentage_discount(0.10),
        0.11,
    )

    assert total == 99900


def test_invalid_item():
    with pytest.raises(ValueError):
        calculate_order_total(
            [OrderItem("Mouse", 0, 1)],
            percentage_discount(0.10),
        )


def test_discount_policy_is_injected():
    items = [OrderItem("Mouse", 100000, 1)]
    total = calculate_order_total(
        items,
        percentage_discount(0.20),
        0.11,
    )

    assert total == 88800