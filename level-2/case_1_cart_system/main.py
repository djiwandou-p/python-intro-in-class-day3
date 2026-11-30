# level_2_junior_engineer/case_1_cart_system/main.py

from cart import add_item, calculate_cart_total, format_receipt

cart = []
add_item(cart, "Laptop", 8500000, 1)
add_item(cart, "Mouse", 250000, 2)

print(format_receipt(cart, "Budi", discount_rate=0.10))
print(calculate_cart_total(cart, discount_rate=0.10))