# level_2_junior_engineer/case_1_cart_system/cart.py

def add_item(cart, name, price, quantity):
    if price <= 0:
        raise ValueError("Price must be greater than zero")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    cart.append(
        {
            "name": name,
            "price": price,
            "quantity": quantity,
        }
    )
    return cart


def calculate_line_total(item):
    return item["price"] * item["quantity"]


def calculate_cart_subtotal(cart):
    return sum(calculate_line_total(item) for item in cart)


def calculate_discount(subtotal, discount_rate=0.0):
    if discount_rate < 0 or discount_rate > 1:
        raise ValueError("Discount rate must be between 0 and 1")

    return subtotal * discount_rate


def calculate_tax(amount, tax_rate=0.11):
    return amount * tax_rate


def calculate_cart_total(cart, discount_rate=0.0, tax_rate=0.11):
    subtotal = calculate_cart_subtotal(cart)
    discount = calculate_discount(subtotal, discount_rate)
    after_discount = subtotal - discount
    tax = calculate_tax(after_discount, tax_rate)
    return after_discount + tax


def format_receipt(cart, customer_name, discount_rate=0.0, tax_rate=0.11):
    subtotal = calculate_cart_subtotal(cart)
    discount = calculate_discount(subtotal, discount_rate)
    after_discount = subtotal - discount
    tax = calculate_tax(after_discount, tax_rate)
    total = after_discount + tax

    lines = [f"RECEIPT - {customer_name}"]

    for item in cart:
        lines.append(
            f"{item['name']} x{item['quantity']} "
            f"= Rp{calculate_line_total(item):,.0f}"
        )

    lines.append(f"Subtotal: Rp{subtotal:,.0f}")
    lines.append(f"Discount: Rp{discount:,.0f}")
    lines.append(f"Tax: Rp{tax:,.0f}")
    lines.append(f"Total: Rp{total:,.0f}")

    return "\n".join(lines)