# level_0_non_tech/case_1_discount_calculator/main.py

def calculate_discount(price, discount_percent=10):
    """Menghitung jumlah diskon dari harga."""
    return price * discount_percent / 100


def calculate_final_price(price, discount_percent=10):
    """Menghitung harga akhir setelah diskon."""
    discount = calculate_discount(price, discount_percent)
    return price - discount


if __name__ == "__main__":
    print(calculate_final_price(100000))
    print(calculate_final_price(250000, 20))