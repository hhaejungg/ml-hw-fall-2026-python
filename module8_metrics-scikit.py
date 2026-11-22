import numpy as np
from sklearn.metrics import precision_score, recall_score

n = int(input("Enter N: "))

x = np.zeros(n, dtype=int)
y = np.zeros(n, dtype=int)

for i in range(n):
    x[i] = int(input(f"Point {i + 1} x: "))
    y[i] = int(input(f"Point {i + 1} y: "))

print("Precision:", precision_score(x, y, zero_division=0))
print("Recall:", recall_score(x, y, zero_division=0))
