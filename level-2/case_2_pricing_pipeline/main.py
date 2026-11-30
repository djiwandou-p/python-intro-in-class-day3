# level_2_junior_engineer/case_2_pricing_pipeline/main.py

from pricing import process_price

prices = [75000, 150000, 750000]

for price in prices:
    print(process_price(price))