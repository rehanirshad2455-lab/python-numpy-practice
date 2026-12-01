import numpy as np

# Raw 1D sales data (28 days total: 4 stores x 7 days)
raw_sales = [
    1200, 1500, 1100, 1800, 2100, 2500, 2300,  # Store 1
    900,  950,  1000, 1100, 1300, 1600, 1550,  # Store 2
    2000, 2100, 1950, 2200, 2600, 3100, 2900,  # Store 3
    800,  750,  850,  900,  1100, 1400, 1300   # Store 4
]

sales = np.array(raw_sales).reshape(4, 7)
print("1. Sales Matrix (4x7):\n", sales)

store_totals = np.sum(sales, axis=1)
print("\n2. Har Store ki Total Sales:", store_totals)