import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import GridSearchCV, PredefinedSplit
from sklearn.metrics import accuracy_score


def read_number(prompt, kind, min_value=None):
    # Keep asking until the input is valid
    while True:
        try:
            value = kind(input(prompt))
            if min_value is None or value >= min_value:
                return value
        except ValueError:
            pass
        print("Invalid input, try again.")


def read_pairs(count, name):
    x = np.zeros((count, 1))          # X must be 2D for scikit-learn
    y = np.zeros(count, dtype=int)
    for i in range(count):
        x[i, 0] = read_number(f"{name} pair {i + 1} - x: ", float)
        y[i] = read_number(f"{name} pair {i + 1} - y: ", int, 0)
    return x, y


# 1. Read the training set and the test set
n = read_number("Enter N: ", int, 1)
x_train, y_train = read_pairs(n, "Train")

m = read_number("Enter M: ", int, 1)
x_test, y_test = read_pairs(m, "Test")

# 2. Put both sets together and mark which rows are train (-1) and test (0)
x_all = np.vstack((x_train, x_test))
y_all = np.concatenate((y_train, y_test))
split = PredefinedSplit(np.concatenate((np.full(n, -1), np.zeros(m))))

# 3. Try k = 1..10 (k cannot be larger than N)
params = {"n_neighbors": list(range(1, min(10, n) + 1))}
grid = GridSearchCV(KNeighborsClassifier
