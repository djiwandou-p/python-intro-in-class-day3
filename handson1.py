# Hands-On 1: Defining and Using Functions

# ── PART A: Greeting Function ────────────────────────────────────────────────
# TODO: Define greet(name) that returns "Hello, {name}! Welcome to our store."
def greet(name):
    return f"Hello, {name}! Welcome to our store."

print(greet("Alice"))
print(greet("Bob"))
message = greet("Charlie")
print(f"Stored message: {message}")

# ── PART B: Understanding print() vs return ──────────────────────────────────
def show_final_price_v1(price):
    discount = price * 0.10
    print(price - discount)

def calculate_final_price(price):
    discount = price * 0.10
    return price - discount

print("\n--- Testing show_final_price_v1 ---")
result1 = show_final_price_v1(100000)
print(f"Stored result1: {result1}")   # What prints here?

print("\n--- Testing calculate_final_price ---")
result2 = calculate_final_price(100000)
print(f"Stored result2: {result2}\n")   # What prints here?

# ── PART C: Solve the warm-up problem ────────────────────────────────────────
prices = [100000, 250000, 75000, 500000]

for price in prices:
    final = calculate_final_price(price)
    print(f"Price {price}: final = {final}")