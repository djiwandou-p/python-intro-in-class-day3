def apply_tiered_discount(price):
    if price < 100000:
        return price * 0.05
    elif price <= 500000:
        return price * 0.10
    else:
        return price * 0.15