# level_3_mid_level_engineer/case_2_data_pipeline/pipeline.py

from typing import Callable, Iterable


def clean_price(value: str) -> float:
    cleaned = value.replace("Rp", "").replace(",", "").strip()

    try:
        return float(cleaned)
    except ValueError as error:
        raise ValueError(f"Invalid price format: {value}") from error


def apply_discount(price: float, discount_rate: float = 0.0) -> float:
    if price < 0:
        raise ValueError("Price cannot be negative")

    return price - (price * discount_rate)


def format_price(price: float) -> str:
    return f"Rp{price:,.0f}"


def run_pipeline(
    prices: Iterable[str],
    discount_rate: float = 0.0,
    formatter: Callable[[float], str] = format_price,
) -> list[str]:
    results = []

    for raw_price in prices:
        price = clean_price(raw_price)
        discounted = apply_discount(price, discount_rate)
        results.append(formatter(discounted))

    return results