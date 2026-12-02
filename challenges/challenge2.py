def add_item(cart, name, price, qty):
    cart.append({"name": name, "price": price, "qty": qty})
    return cart

def get_cart_total(cart, discount_rate=0.0):
    subtotal = sum(item["price"] * item["qty"] for item in cart)
    discount = subtotal * discount_rate
    after_discount = subtotal - discount
    return after_discount + (after_discount * 0.11)

def print_receipt(cart, customer_name):
    print(f"Receipt for {customer_name}")
    for item in cart:
        print(f"{item['name']} x{item['qty']} = Rp{item['price'] * item['qty']:,}")