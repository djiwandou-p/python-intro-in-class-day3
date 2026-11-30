# level_3_mid_level_engineer/case_1_order_service/order_service.py

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class OrderItem:
    name: str
    price: float
    quantity: int


def validate_order_item(item: OrderItem) -> None:
    if item.price <= 0:
        raise ValueError("Price must be greater than zero")

    if item.quantity <= 0:
        raise ValueError("Quantity must be greater than zero")


def calculate_item_total(item: OrderItem) -> float:
    validate_order_item(item)
    return item.price * item.quantity


def calculate_order_subtotal(items: list[OrderItem]) -> float:
    return sum(calculate_item_total(item) for item in items)


def calculate_discount(
    subtotal: float,
    discount_policy: Callable[[float], float],
) -> float:
    return discount_policy(subtotal)


def calculate_tax(amount: float, tax_rate: float = 0.11) -> float:
    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative")

    return amount * tax_rate


def calculate_order_total(
    items: list[OrderItem],
    discount_policy: Callable[[float], float],
    tax_rate: float = 0.11,
) -> float:
    subtotal = calculate_order_subtotal(items)
    discount = calculate_discount(subtotal, discount_policy)
    after_discount = subtotal - discount
    tax = calculate_tax(after_discount, tax_rate)
    return after_discount + tax


def percentage_discount(rate: float) -> Callable[[float], float]:
    def policy(subtotal: float) -> float:
        return subtotal * rate

    return policy