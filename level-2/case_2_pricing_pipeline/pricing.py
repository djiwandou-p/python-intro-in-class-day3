# level_2_junior_engineer/case_2_pricing_pipeline/pricing.py

def normalize_price(price):
    if not isinstance(price, (int, float)):
        raise TypeError("Price must be a number")

    return int(price)


def apply_discount(price, discount_rate=0.0):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if discount_rate < 0 or discount_rate > 1:
        raise ValueError("Discount rate must be between 0 and 1")

    return price - (price * discount_rate)


def apply_tiered_discount(price):
    if price < 100000:
        rate = 0.05
    elif price <= 500000:
        rate = 0.10
    else:
        rate = 0.15

    return apply_discount(price, rate)


def format_price(price):
    return f"Rp{price:,.0f}"


def process_price(price):
    normalized = normalize_price(price)
    discounted = apply_tiered_discount(normalized)
    return format_price(discounted)