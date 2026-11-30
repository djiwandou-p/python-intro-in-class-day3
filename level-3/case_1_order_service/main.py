# level_3_mid_level_engineer/case_1_order_service/main.py

from order_service import OrderItem, calculate_order_total, percentage_discount

items = [
    OrderItem(name="Laptop", price=8500000, quantity=1),
    OrderItem(name="Mouse", price=250000, quantity=2),
]

total = calculate_order_total(
    items=items,
    discount_policy=percentage_discount(0.10),
    tax_rate=0.11,
)

print(f"Order total: Rp{total:,.0f}")