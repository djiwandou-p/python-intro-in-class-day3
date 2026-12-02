def normalize_price(price):
    return int(price)

def apply_discount(price, rate):
    return price - (price * rate)

def format_price(price):
    return f"Rp{price:,.0f}"

def process_price(price, discount_rate):
    normalized = normalize_price(price)
    discounted = apply_discount(normalized, discount_rate)
    return format_price(discounted)