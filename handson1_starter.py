# Hands-On 1: Defining and Using Functions

# ── PART A: Greeting Function ────────────────────────────────────────────────
# TODO: Define greet(name) that returns "Hello, {name}! Welcome to our store."
def greet(name):
    # YOUR CODE HERE
    pass

print(greet("Alice"))
print(greet("Bob"))
message = greet("Charlie")
print(f"Stored message: {message}")

# ── PART B: Understanding print() vs return ──────────────────────────────────
# Version 1: print() inside (observe what gets stored)
def show_final_price_v1(price):
    discount = price * 0.10
    print(price - discount)   # displays value but does NOT return it

# Version 2: return (the correct approach)
def calculate_final_price(price):
    # TODO: apply 10% discount and RETURN the final price
    pass

print("\n--- Testing show_final_price_v1 ---")
result1 = show_final_price_v1(100000)
print(f"Stored result: {result1}")   # What prints here?

print("\n--- Testing calculate_final_price ---")
result2 = calculate_final_price(100000)
print(f"Stored result: {result2}")   # What prints here?

# ── PART C: Solve the warm-up problem ────────────────────────────────────────
prices = [100000, 250000, 75000, 500000]

# TODO: Loop through prices and call calculate_final_price() for each
# Print: "Price {price}: final = {final}"
for price in prices:
    # YOUR CODE HERE
    pass