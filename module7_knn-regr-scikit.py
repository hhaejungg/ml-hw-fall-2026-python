import numpy as np
from sklearn.neighbors import KNeighborsRegressor

N = int(input("Enter N (positive integer): "))
k = int(input("Enter k (positive integer): "))

# Data initialization (NumPy)
X_train = np.zeros((N, 1))
y_train = np.zeros(N)

# Data insertion (NumPy)
for i in range(N):
    X_train[i, 0] = float(input(f"Enter x value of point {i + 1}: "))
    y_train[i] = float(input(f"Enter y value of point {i + 1}: "))

X = float(input("Enter X: "))

# k-NN Regression (scikit-learn)
if k <= N:
    model = KNeighborsRegressor(n_neighbors=k)
    model.fit(X_train, y_train)
    Y = model.predict([[X]])[0]
    print("Result (Y):", Y)
else:
    print("Error: k must be less than or equal to N.")

# Variance of labels
print("Variance of labels:", np.var(y_train))
