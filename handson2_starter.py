# Hands-On 2: Default Parameters & Keyword Arguments

# ── PART A: calculate_tax with default tax rate ──────────────────────────────
# Returns the TAX AMOUNT only (not the total price)
def calculate_tax(price, tax_rate=0.11):
    # YOUR CODE HERE
    pass

print("--- Default 11% tax ---")
print(calculate_tax(100000))       # Expected: 11000.0
print(calculate_tax(250000))       # Expected: 27500.0

print("\n--- Custom rates ---")
print(calculate_tax(100000, 0.20))              # Expected: 20000.0
print(calculate_tax(100000, tax_rate=0.05))     # Expected: 5000.0 (keyword arg)

# ── PART B: Add optional discount parameter ───────────────────────────────────
# Redefine: apply discount first, then calculate tax on the discounted price
def calculate_tax(price, tax_rate=0.11, discount=0.0):
    discounted_price = price - (price * discount)
    # TODO: return the tax amount on discounted_price
    pass

print("\n--- Extended calculate_tax ---")
print(calculate_tax(100000))                            # No discount, 11% tax
print(calculate_tax(100000, discount=0.10))             # 10% off, 11% tax (skip tax_rate!)
print(calculate_tax(100000, tax_rate=0.20))             # No discount, 20% tax
print(calculate_tax(100000, tax_rate=0.20, discount=0.10))  # 10% off, 20% tax

# ── PART C: Tax summary table ─────────────────────────────────────────────────
prices = [50000, 100000, 250000, 500000]
print("\n--- Tax Summary ---")
print(f"{'Price':<15} {'Tax (11%)':<15}")
print("-" * 30)
for price in prices:
    # TODO: call calculate_tax(price) and print the row
    pass