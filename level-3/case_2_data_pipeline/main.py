# level_3_mid_level_engineer/case_2_data_pipeline/main.py

from pipeline import run_pipeline

prices = ["Rp100,000", "Rp250,000", "Rp500,000"]

print(run_pipeline(prices, discount_rate=0.10))