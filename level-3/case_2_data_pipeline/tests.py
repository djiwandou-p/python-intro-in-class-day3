# level_3_mid_level_engineer/case_2_data_pipeline/tests.py

import pytest

from pipeline import clean_price, run_pipeline


def test_clean_price():
    assert clean_price("Rp100,000") == 100000.0


def test_invalid_price():
    with pytest.raises(ValueError):
        clean_price("abc")


def test_pipeline():
    result = run_pipeline(
        ["Rp100,000", "Rp200,000"],
        discount_rate=0.10,
    )

    assert result == ["Rp90,000", "Rp180,000"]