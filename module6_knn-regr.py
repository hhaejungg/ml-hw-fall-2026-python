import numpy as np

# Read N and k
N = int(input("Enter N: "))
k = int(input("Enter k: "))

# Create empty arrays for x and y
x_values = np.zeros(N)
y_values = np.zeros(N)

# Read N points
for i in range(N):
    x_values[i] = float(input(f"Point {i + 1} - enter x: "))
    y_values[i] = float(input(f"Point {i + 1} - enter y: "))

# Read X
X = float(input("Enter X: "))

# k-NN Regression
if k <= N:
    distances = np.abs(x_values - X)
    nearest = np.argsort(distances)[:k]
    Y = np.mean(y_values[nearest])
    print("Result Y:", Y)
else:
    print("Error: k must be less than or equal to N")
