
import numpy as np

# Row represents products and columns represent sales
sales = np.array([
    [100, 120, 340, 160, 135],
    [141, 152, 152, 163, 110],
    [132, 156, 164, 152, 105]
])

print(sales)

products = np.array(["Laptop", "Mouse", "Head Phone", "Mobile", "Laptop stand"])

# Total sales per product
total_sales = sales.sum(axis=0)
print("Total sales:", total_sales)

# Average sales per day
daily_avg = sales.mean(axis=0)
print("Average sales:", daily_avg)

# Best selling product
print("Best selling product:", products[np.argmax(total_sales)])

# Columns: Patient 1, Patient 2, Patient 3
heart_rate = np.array([
    [23, 28, 99],
    [87, 89, 12],
    [54, 62, 12]
])

print(heart_rate)

# Average heart rate for each patient
print("Average:", heart_rate.mean(axis=0))

# Highest heart rate for each patient
print("Maximum:", heart_rate.max(axis=0))

# Readings above threshold 80
print("Above 80:", heart_rate > 80)
