# Hands-On: Invoice Calculator
# Follow Single Responsibility — one function per calculation

# TODO 1: calculate_discount
def calculate_discount(price, discount_rate=0.10):
    return price * discount_rate


# TODO 2: calculate_tax
# Applies discount first, then calculates PPN on the discounted price
def calculate_tax(price, tax_rate=0.11, discount=0.0):
    discounted_price = price - (price * discount)
    return discounted_price * tax_rate


# TODO 3: calculate_total
# Calls calculate_discount and calculate_tax internally
# Returns: (price - discount) + tax
def calculate_total(price, discount_rate=0.10, tax_rate=0.11):
    discount = calculate_discount(price, discount_rate)
    after_discount = price - discount
    tax = calculate_tax(price, tax_rate=tax_rate, discount=discount_rate)
    return after_discount + tax


# ── Main program ──────────────────────────────────────────────────────────────
products = [
    {"name": "Laptop",   "price": 8500000, "discount_rate": 0.10},
    {"name": "Mouse",    "price": 250000,  "discount_rate": 0.05},
    {"name": "Keyboard", "price": 450000,  "discount_rate": 0.0},
]

print("=" * 70)
print(f"{'INVOICE SUMMARY':^70}")
print("=" * 70)
print(f"{'Product':<12} {'Price':>12} {'Discount':>12} {'Tax':>12} {'Total':>12}")
print("-" * 70)

for product in products:
    price = product["price"]
    discount = calculate_discount(
        price,
        discount_rate=product.get("discount_rate", 0.0),
    )
    tax = calculate_tax(
        price,
        discount=product.get("discount_rate", 0.0),
    )
    total = calculate_total(
        price,
        discount_rate=product.get("discount_rate", 0.0),
    )

    print(
        f"{product['name']:<12} "
        f"Rp{price:>12,.0f} "
        f"Rp{discount:>11,.0f} "
        f"Rp{tax:>11,.0f} "
        f"Rp{total:>11,.0f}"
    )
    
print("=" * 70)