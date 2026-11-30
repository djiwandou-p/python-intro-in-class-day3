# level_1_associate_junior/case_1_invoice_calculator/main.py

def calculate_discount(price, discount_rate=0.10):
    return price * discount_rate


def calculate_tax(price, tax_rate=0.11, discount=0.0):
    discounted_price = price - (price * discount)
    return discounted_price * tax_rate


def calculate_total(price, discount_rate=0.10, tax_rate=0.11):
    discount = calculate_discount(price, discount_rate)
    after_discount = price - discount
    tax = calculate_tax(price, tax_rate=tax_rate, discount=discount_rate)
    return after_discount + tax


def format_currency(amount, currency="IDR"):
    return f"{currency} {amount:,.0f}"


if __name__ == "__main__":
    price = 100000

    print(format_currency(calculate_total(price, discount_rate=0.10)))