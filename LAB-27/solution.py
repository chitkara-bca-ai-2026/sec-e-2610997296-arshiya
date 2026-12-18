import numpy as np

print("=======================")
print("DATA ANALYSIS & VARIATION TOOL")
print("=======================\n")

n = int(input("How many values do you want to analyze? "))
values = []

for i in range(1, n + 1):
    val = float(input(f"Enter value {i}: "))
    values.append(val)

arr = np.array(values)
mean_val = np.mean(arr)
var_val = np.var(arr)
std_val = np.std(arr)
above_mean = arr[arr > mean_val]

print("\n--- Dataset Summary ---")
print(f"Values Entered : {arr}")
print(f"Total Count    : {arr.size}")
print(f"Sum            : {np.sum(arr):.2f}")
print(f"Mean (Average) : {mean_val:.2f}")
print(f"Minimum        : {np.min(arr):.2f}")
print(f"Maximum        : {np.max(arr):.2f}")

print("\n--- Spread & Variation Measures ---")
print(f"Variance (var) : {var_val:.2f}")
print(f"Std Deviation (std): {std_val:.2f}")
if std_val > 10:
    print("Spread Insight : High variation (values are widely spread out).")
else:
    print("Spread Insight : Low variation (values are closely clustered).")

print("\n--- Values Above Mean ---")
print(f"Above-Mean Values : {above_mean}")
print(f"Count Above Mean  : {above_mean.size}")
print("=======================")