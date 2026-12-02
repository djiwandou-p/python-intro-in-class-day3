def is_valid_price(price):
    return isinstance(price, (int, float)) and price > 0

def calculate_discount(price, rate=0.10):
    if not is_valid_price(price):
        return 0
    return price * rate