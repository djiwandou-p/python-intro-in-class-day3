# level_2_junior_engineer/case_2_pricing_pipeline/tests.py

import pytest

from pricing import (
    apply_tiered_discount,
    format_price,
    normalize_price,
    process_price,
)


def test_normalize_price():
    assert normalize_price(100000.75) == 100000


def test_invalid_price_type():
    with pytest.raises(TypeError):
        normalize_price("100000")


def test_tiered_discount_low():
    assert apply_tiered_discount(100000) == 90000


def test_tiered_discount_high():
    assert apply_tiered_discount(600000) == 510000


def test_process_price():
    assert process_price(100000) == "Rp90,000"